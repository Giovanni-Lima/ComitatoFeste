using System.Globalization;
using System.Security.Cryptography;
using System.Text;
using ComitatoFeste.CashExtractor;
using ComitatoFeste.Data;
using ComitatoFeste.Domain;
using Microsoft.EntityFrameworkCore;

const string DefaultGroup = "Comitato feste 87";
const string DefaultConnection = "Host=localhost;Port=5432;Database=postgres;Username=postgres;Password=postgres";

var groupName = DefaultGroup;
DateOnly? since = null;
var reextract = false;
var dryRun = false;
var limit = 0;       // 0 = nessun limite
var delayMs = 2000;  // pausa tra un punto e il successivo (chiamata singola per punto, non a batch come l'Embedder)

for (var i = 0; i < args.Length; i++)
{
    switch (args[i])
    {
        case "--group" when i + 1 < args.Length:
            groupName = args[++i];
            break;
        case "--since" when i + 1 < args.Length:
            if (!DateOnly.TryParseExact(args[++i], "yyyy-MM-dd", CultureInfo.InvariantCulture, DateTimeStyles.None, out var s))
            {
                Console.Error.WriteLine("--since vuole una data yyyy-MM-dd.");
                return 2;
            }
            since = s;
            break;
        case "--reextract":
            reextract = true;
            break;
        case "--dry-run":
            dryRun = true;
            break;
        case "--limit" when i + 1 < args.Length:
            limit = int.Parse(args[++i], CultureInfo.InvariantCulture);
            break;
        case "--delay-ms" when i + 1 < args.Length:
            delayMs = int.Parse(args[++i], CultureInfo.InvariantCulture);
            break;
        case "--help" or "-h":
            Console.WriteLine("uso: ComitatoFeste.CashExtractor [opzioni]");
            Console.WriteLine("  (senza opzioni)   estrae le cifre dei punti nuovi o cambiati (idempotente: serve anche da backfill)");
            Console.WriteLine("  --group <nome>    gruppo WhatsApp (default: \"Comitato feste 87\")");
            Console.WriteLine("  --since <data>    considera solo i punti da yyyy-MM-dd in poi (default: tutta la storia)");
            Console.WriteLine("  --reextract       ri-estrae anche i punti già aggiornati (ignora l'hash); rispetta comunque IsVerified/IsHidden");
            Console.WriteLine("  --limit <n>       elabora al massimo n punti (default: tutti)");
            Console.WriteLine("  --delay-ms <n>    pausa tra un punto e il successivo (default: 2000)");
            Console.WriteLine("  --dry-run         conta i punti da estrarre ma non chiama i modelli né scrive");
            Console.WriteLine("  exit code: 0 ok (anche con punti singoli saltati, si ritenta al run successivo) · 1 errore · 2 argomenti · 3 db irraggiungibile · 4 migration mancanti");
            return 0;
        default:
            Console.Error.WriteLine($"argomento non riconosciuto: {args[i]} (usa --help)");
            return 2;
    }
}

var geminiKey = GeminiKey.Resolve();
var groqKey = GroqKey.Resolve();
if (string.IsNullOrWhiteSpace(geminiKey) && string.IsNullOrWhiteSpace(groqKey) && !dryRun)
{
    Console.Error.WriteLine("nessuna chiave disponibile: imposta GEMINI_API_KEY/gemini.key.txt e/o GROQ_API_KEY/key.txt.");
    return 2;
}

var connection = Environment.GetEnvironmentVariable("COMITATOFESTE_CONNECTION") ?? DefaultConnection;
var options = new DbContextOptionsBuilder<ComitatoFesteDbContext>().UseComitatoFesteNpgsql(connection).Options;
await using var db = new ComitatoFesteDbContext(options);

if (!await db.Database.CanConnectAsync())
{
    Console.Error.WriteLine("impossibile connettersi al database (controlla COMITATOFESTE_CONNECTION).");
    return 3;
}
if ((await db.Database.GetPendingMigrationsAsync()).Any())
{
    Console.Error.WriteLine("il database ha migration non applicate: esegui 'dotnet ef database update'.");
    return 4;
}

using var cts = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; cts.Cancel(); };
var ct = cts.Token;

// --- punti candidati: stessa vista "pulita" dell'Embedder (niente rumore, niente vocali non
// ancora digeriti), più il filtro --since -------------------------------------------------------
var sinceUtc = since is { } d ? RomeTime.DayRangeUtc(d).StartUtc : (DateTimeOffset?)null;

var pointsQuery =
    from p in db.DigestPoints
    where p.Group.Name == groupName
          && p.Type != DigestPointType.Rumore
          && (p.MediaAsset == null || p.MediaAsset.MediaType != MediaType.Audio || p.MediaAsset.TranscribedAt != null)
    select p;

if (sinceUtc is { } su)
    pointsQuery = pointsQuery.Where(p => p.OccurredAt >= su);

var points = await pointsQuery
    .OrderBy(p => p.OccurredAt).ThenBy(p => p.Id)
    .Select(p => new { p.Id, p.OccurredAt, Author = p.Member.DisplayName, p.Text })
    .ToListAsync(ct);

var existingByPoint = await db.CashEntries
    .Where(c => points.Select(p => p.Id).Contains(c.DigestPointId))
    .GroupBy(c => c.DigestPointId)
    .Select(g => new
    {
        DigestPointId = g.Key,
        HasProtected = g.Any(c => c.IsVerified || c.IsHidden),
        AnyHash = g.Select(c => c.InputSha256).FirstOrDefault(),
    })
    .ToDictionaryAsync(x => x.DigestPointId, ct);

// Candidati: niente voci protette (admin ha corretto/nascosto), e (mai estratto, oppure il testo
// è cambiato dall'ultima estrazione, oppure --reextract), e il pre-filtro vede un possibile
// riferimento a soldi (risparmia le chiamate sulla stragrande maggioranza dei punti).
var candidates = points
    .Where(p => !existingByPoint.TryGetValue(p.Id, out var ex) || !ex.HasProtected)
    .Select(p => new
    {
        p.Id,
        p.OccurredAt,
        p.Author,
        p.Text,
        Hash = Hash($"{p.Author}:{p.Text}"),
        Existing = existingByPoint.GetValueOrDefault(p.Id),
    })
    .Where(p => p.Existing is null || p.Existing.AnyHash != p.Hash || reextract)
    .Where(p => MoneySignalFilter.MayMentionMoney(p.Text))
    .ToList();

if (limit > 0)
    candidates = candidates.Take(limit).ToList();

var protectedCount = points.Count(p => existingByPoint.TryGetValue(p.Id, out var ex) && ex.HasProtected);
Console.WriteLine(
    $"{points.Count} punti nella vista pulita{(since is { } sd ? $" da {sd:yyyy-MM-dd}" : "")}, " +
    $"{protectedCount} con voci protette (IsVerified/IsHidden, mai toccate), " +
    $"{candidates.Count} da estrarre{(dryRun ? " (dry-run, niente chiamate né scritture)" : "")}.");

if (dryRun || candidates.Count == 0)
    return 0;

var client = new CashExtractionClient(new HttpClient { Timeout = TimeSpan.FromMinutes(1) }, geminiKey, groqKey);
if (!client.IsConfigured)
{
    Console.Error.WriteLine("nessun modello disponibile (chiavi mancanti).");
    return 2;
}

// Soggetti/eventi già noti, per coerenza delle etichette: calcolati una volta a inizio run,
// poi aggiornati in memoria (senza round-trip al DB) man mano che se ne scoprono di nuovi.
var knownSubjects = (await db.CashEntries.Where(c => !c.IsHidden).Select(c => c.Subject).Distinct().Take(50).ToListAsync(ct))
    .ToHashSet(StringComparer.OrdinalIgnoreCase);
var knownEvents = (await db.CashEntries.Where(c => !c.IsHidden && c.EventName != null).Select(c => c.EventName!).Distinct().Take(50).ToListAsync(ct))
    .ToHashSet(StringComparer.OrdinalIgnoreCase);

var extractedPoints = 0;
var extractedEntries = 0;
var skippedPoints = 0;

try
{
    foreach (var p in candidates)
    {
        ct.ThrowIfCancellationRequested();

        List<ExtractedCashEntry> entries;
        string model;
        try
        {
            (entries, model) = await client.ExtractAsync(groupName, p.Author, p.Text, knownSubjects.ToList(), knownEvents.ToList(), ct);
        }
        catch (InvalidOperationException ex)
        {
            Console.WriteLine($"  [{p.OccurredAt:yyyy-MM-dd HH:mm}] {p.Author}: saltato ({ex.Message})");
            skippedPoints++;
            if (delayMs > 0)
                await Task.Delay(delayMs, ct);
            continue;
        }

        // Sostituzione: rimuove le voci non protette già presenti per questo punto (testo
        // cambiato o --reextract) e scrive quelle appena estratte. Le voci protette (filtrate a
        // monte dai candidati) non vengono mai toccate.
        var toRemove = await db.CashEntries
            .Where(c => c.DigestPointId == p.Id && !c.IsVerified && !c.IsHidden)
            .ToListAsync(ct);
        db.CashEntries.RemoveRange(toRemove);

        var now = DateTimeOffset.UtcNow;
        foreach (var e in entries)
        {
            db.CashEntries.Add(new CashEntry
            {
                DigestPointId = p.Id,
                Kind = Enum.Parse<CashEntryKind>(e.Kind, true),
                Subject = e.Subject,
                EventName = e.EventName,
                Counterparty = e.Counterparty,
                Amount = e.Amount,
                AmountMax = e.AmountMax,
                IsApproximate = e.IsApproximate,
                Unit = e.Unit == "a persona" ? CashEntryUnit.APersona : e.Unit == "a pezzo" ? CashEntryUnit.APezzo : CashEntryUnit.Totale,
                VatNote = e.VatNote,
                Status = e.Status is null ? null : Enum.Parse<CashEntryStatus>(e.Status, true),
                AsOfDate = e.AsOfDate,
                Model = model,
                InputSha256 = p.Hash,
                ExtractedAt = now,
                IsVerified = false,
                IsHidden = false,
            });

            knownSubjects.Add(e.Subject);
            if (e.EventName is not null)
                knownEvents.Add(e.EventName);
        }

        await db.SaveChangesAsync(ct);
        extractedPoints++;
        extractedEntries += entries.Count;
        Console.WriteLine($"  [{p.OccurredAt:yyyy-MM-dd HH:mm}] {p.Author} ({model}): {entries.Count} voce/i");

        if (delayMs > 0)
            await Task.Delay(delayMs, ct);
    }
}
catch (OperationCanceledException)
{
    Console.WriteLine($"interrotto: {extractedPoints}/{candidates.Count} punti elaborati (già salvati).");
    return 130;
}

Console.WriteLine($"fatto: {extractedPoints} punti estratti ({extractedEntries} voci), {skippedPoints} saltati (tutti i modelli saturi/non disponibili — ritentati al prossimo run).");
return 0;

static string Hash(string input) =>
    Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(input))).ToLowerInvariant();
