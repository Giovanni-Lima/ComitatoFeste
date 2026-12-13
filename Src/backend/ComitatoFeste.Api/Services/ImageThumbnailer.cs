using ComitatoFeste.Data;
using ComitatoFeste.Domain;
using Microsoft.EntityFrameworkCore;
using SkiaSharp;

namespace ComitatoFeste.Api.Services;

/// <summary>
/// Genera versioni WebP ridimensionate delle immagini servite dagli endpoint blob (foto
/// profilo e media) e le **persiste** in <c>ImageThumbnails</c>: così ogni <c>(sorgente,
/// larghezza)</c> si ridimensiona una volta sola nella vita e le richieste "calde" leggono
/// una riga piccola dal DB senza decodificare nulla né il blob originale. Vedi CLAUDE.md
/// "Prossimi passi noti" punto 5c.
///
/// Servizio **scoped** (usa il <see cref="ComitatoFesteDbContext"/> della richiesta); il
/// freno alla concorrenza è statico perché limita una risorsa globale — la RAM: Skia
/// tiene l'immagine decompressa in memoria (una JPEG da 600 KB può essere decine di MB) e il
/// free tier ha 512 MB.
/// </summary>
public sealed class ImageThumbnailer
{
    /// <summary>Larghezze ammesse (il resto → nessun thumbnail, si serve l'originale). Poche
    /// per limitare le righe per immagine. Pensate retina: 192 avatar, 480 tile griglia
    /// Media, 960 foto inline nelle card.</summary>
    private static readonly int[] AllowedWidths = { 192, 480, 960 };

    private static readonly SemaphoreSlim Gate = new(2, 2);

    private readonly ComitatoFesteDbContext _db;
    private readonly IBlobStore? _store;

    public ImageThumbnailer(ComitatoFesteDbContext db, BlobStoreHolder blobs)
    {
        _db = db;
        _store = blobs.Store;
    }

    public static bool IsAllowedWidth(int w) => Array.IndexOf(AllowedWidths, w) >= 0;

    /// <summary>
    /// WebP di larghezza <paramref name="width"/> (mai ingrandito) per la sorgente
    /// <paramref name="kind"/>/<paramref name="sourceId"/>. Se esiste già in
    /// <c>ImageThumbnails</c> per lo stesso <paramref name="sourceSha256"/> lo restituisce
    /// senza altro lavoro; altrimenti chiama <paramref name="loadOriginal"/> (che scarica il
    /// blob grande), genera, salva e restituisce. <c>null</c> se i byte non sono un'immagine
    /// decodificabile (il chiamante ripiega sull'originale).
    /// </summary>
    public async Task<byte[]?> GetWebpAsync(
        string kind, int sourceId, int width, string sourceSha256,
        Func<Task<byte[]>> loadOriginal, CancellationToken ct)
    {
        var hit = await FindAsync(kind, sourceId, width, sourceSha256, ct);
        if (hit is not null) return hit;

        await Gate.WaitAsync(ct);
        try
        {
            hit = await FindAsync(kind, sourceId, width, sourceSha256, ct);   // un'altra richiesta può averlo appena inserito
            if (hit is not null) return hit;

            byte[] webp;
            try
            {
                var resized = ResizeToWebp(await loadOriginal(), width);
                if (resized is null) return null;
                webp = resized;
            }
            catch (Exception) when (!ct.IsCancellationRequested)
            {
                return null;   // formato non supportato / immagine corrotta
            }

            // Con R2 configurato i byte vanno lì e la riga resta come indice (Content null):
            // lo spazio su Aiven è il vincolo. Se l'upload fallisce si serve comunque il WebP
            // appena generato, senza persisterlo (si riproverà alla prossima richiesta).
            var stored = false;
            if (_store is not null)
            {
                try
                {
                    await _store.PutAsync(BlobKeys.Thumbnail(kind, sourceId, width, sourceSha256), webp, "image/webp", ct);
                    stored = true;
                }
                catch (Exception) when (!ct.IsCancellationRequested)
                {
                    return webp;
                }
            }

            _db.ImageThumbnails.Add(new ImageThumbnail
            {
                Kind = kind,
                SourceId = sourceId,
                Width = width,
                SourceSha256 = sourceSha256,
                Content = stored ? null : webp,
                ContentType = "image/webp",
                CreatedAt = DateTimeOffset.UtcNow,
            });
            try
            {
                await _db.SaveChangesAsync(ct);
            }
            catch (DbUpdateException)
            {
                // Corsa: un'altra richiesta ha inserito la stessa (Kind, SourceId, Width).
                // I byte sono equivalenti: si scarta la Add e si restituisce quanto generato.
                _db.ChangeTracker.Clear();
            }
            return webp;
        }
        finally
        {
            Gate.Release();
        }
    }

    /// <summary>
    /// Ridimensiona in WebP (mai ingrandendo), applicando l'orientamento EXIF: il WebP prodotto
    /// non conserva i metadati, quindi una foto scattata in verticale va ruotata nei pixel.
    /// Delle immagini animate resta il primo fotogramma. <c>null</c> se non decodificabile.
    /// </summary>
    public static byte[]? ResizeToWebp(byte[] original, int width)
    {
        using var data = SKData.CreateCopy(original);
        using var codec = SKCodec.Create(data);
        if (codec is null) return null;
        using var decoded = SKBitmap.Decode(codec);
        if (decoded is null) return null;

        var origin = codec.EncodedOrigin;
        // Dalla 5ª in poi (LeftTop…LeftBottom) l'immagine è ruotata di 90°: lati scambiati.
        var swap = origin >= SKEncodedOrigin.LeftTop;
        var srcW = swap ? decoded.Height : decoded.Width;
        var srcH = swap ? decoded.Width : decoded.Height;
        var w = Math.Min(width, srcW);
        var h = Math.Max(1, (int)Math.Round((double)srcH * w / srcW));

        // Si scala nell'orientamento del file, poi si ruota la copia già piccola.
        using var scaled = decoded.Resize(
            new SKImageInfo(swap ? h : w, swap ? w : h),
            new SKSamplingOptions(SKFilterMode.Linear, SKMipmapMode.Linear));
        if (scaled is null) return null;

        using var oriented = new SKBitmap(w, h);
        using (var canvas = new SKCanvas(oriented))
        {
            canvas.Clear(SKColors.Transparent);
            canvas.SetMatrix(origin switch
            {
                //                        scaleX skewX transX skewY scaleY transY
                SKEncodedOrigin.TopRight    => Affine(-1,  0, w,  0,  1, 0),
                SKEncodedOrigin.BottomRight => Affine(-1,  0, w,  0, -1, h),
                SKEncodedOrigin.BottomLeft  => Affine( 1,  0, 0,  0, -1, h),
                SKEncodedOrigin.LeftTop     => Affine( 0,  1, 0,  1,  0, 0),
                SKEncodedOrigin.RightTop    => Affine( 0, -1, w,  1,  0, 0),
                SKEncodedOrigin.RightBottom => Affine( 0, -1, w, -1,  0, h),
                SKEncodedOrigin.LeftBottom  => Affine( 0,  1, 0, -1,  0, h),
                _ => SKMatrix.Identity,
            });
            canvas.DrawBitmap(scaled, 0, 0);
        }

        using var webp = oriented.Encode(SKEncodedImageFormat.Webp, 75);
        return webp?.ToArray();
    }

    private static SKMatrix Affine(float scaleX, float skewX, float transX, float skewY, float scaleY, float transY) =>
        new(scaleX, skewX, transX, skewY, scaleY, transY, 0, 0, 1);

    private async Task<byte[]?> FindAsync(string kind, int sourceId, int width, string sha, CancellationToken ct)
    {
        var row = await _db.ImageThumbnails.AsNoTracking()
            .Where(t => t.Kind == kind && t.SourceId == sourceId && t.Width == width && t.SourceSha256 == sha)
            .Select(t => new { t.Content })
            .FirstOrDefaultAsync(ct);
        if (row is null) return null;

        // Riga senza byte → sono in R2. Se l'oggetto manca (null) è un miss: si rigenera.
        return await _store.ResolveAsync(row.Content, BlobKeys.Thumbnail(kind, sourceId, width, sha), ct);
    }
}
