using System.Globalization;
using System.Text.Json;

namespace ComitatoFeste.CashExtractor;

/// <summary>
/// Una voce di cassa così come l'ha restituita il modello, prima di diventare un
/// <c>ComitatoFeste.Domain.CashEntry</c> (stesse categorie, ma qui tutto è stringa/numero grezzo
/// da validare). Un punto del digest produce zero o più di queste voci.
/// </summary>
public sealed record ExtractedCashEntry(
    string Kind,
    string Subject,
    string? EventName,
    string? Counterparty,
    decimal Amount,
    decimal? AmountMax,
    bool IsApproximate,
    string Unit,
    string? VatNote,
    string? Status,
    DateOnly? AsOfDate)
{
    private static readonly string[] AllowedKinds = { "saldo", "entrata", "uscita", "preventivo", "budget" };
    private static readonly string[] AllowedUnits = { "totale", "a persona", "a pezzo" };
    private static readonly string[] AllowedStatuses = { "richiesto", "ricevuto", "accettato", "scartato", "sconosciuto" };

    /// <summary>
    /// Legge l'array JSON restituito dal modello (vedi <c>CashExtractionClient</c> per il prompt e
    /// lo schema atteso). Scarta silenziosamente le voci malformate (kind/unit/status fuori
    /// schema, importo non numerico) invece di far fallire l'intero punto: è più sicuro perdere
    /// una voce dubbia che bloccare l'estrazione delle altre.
    /// </summary>
    public static List<ExtractedCashEntry> ParseArray(string json)
    {
        var result = new List<ExtractedCashEntry>();
        using var doc = JsonDocument.Parse(json);
        if (doc.RootElement.ValueKind != JsonValueKind.Array)
            return result;

        foreach (var el in doc.RootElement.EnumerateArray())
        {
            if (TryParseOne(el, out var entry))
                result.Add(entry!);
        }

        return result;
    }

    private static bool TryParseOne(JsonElement el, out ExtractedCashEntry? entry)
    {
        entry = null;
        try
        {
            var kind = el.GetProperty("kind").GetString()?.Trim().ToLowerInvariant();
            if (kind is null || Array.IndexOf(AllowedKinds, kind) < 0)
                return false;

            var subject = el.GetProperty("subject").GetString()?.Trim();
            if (string.IsNullOrWhiteSpace(subject))
                return false;

            if (!el.TryGetProperty("amount", out var amountEl) || !TryReadDecimal(amountEl, out var amount))
                return false;

            decimal? amountMax = null;
            if (el.TryGetProperty("amountMax", out var amountMaxEl) && TryReadDecimal(amountMaxEl, out var m))
                amountMax = m;

            var isApproximate = el.TryGetProperty("isApproximate", out var ap) && ap.ValueKind == JsonValueKind.True;

            var unit = el.TryGetProperty("unit", out var unitEl) ? unitEl.GetString()?.Trim().ToLowerInvariant() : "totale";
            if (unit is null || Array.IndexOf(AllowedUnits, unit) < 0)
                unit = "totale";

            string? status = null;
            if (el.TryGetProperty("status", out var statusEl) && statusEl.ValueKind == JsonValueKind.String)
            {
                var s = statusEl.GetString()!.Trim().ToLowerInvariant();
                if (Array.IndexOf(AllowedStatuses, s) >= 0)
                    status = s;
            }

            DateOnly? asOfDate = null;
            if (el.TryGetProperty("asOfDate", out var dateEl) && dateEl.ValueKind == JsonValueKind.String
                && DateOnly.TryParseExact(dateEl.GetString(), "yyyy-MM-dd", CultureInfo.InvariantCulture, DateTimeStyles.None, out var d))
                asOfDate = d;

            string? ReadOptionalString(string prop) =>
                el.TryGetProperty(prop, out var v) && v.ValueKind == JsonValueKind.String && !string.IsNullOrWhiteSpace(v.GetString())
                    ? v.GetString()!.Trim()
                    : null;

            entry = new ExtractedCashEntry(
                kind, subject, ReadOptionalString("eventName"), ReadOptionalString("counterparty"),
                amount, amountMax, isApproximate, unit, ReadOptionalString("vatNote"), status, asOfDate);
            return true;
        }
        catch (KeyNotFoundException)
        {
            return false;
        }
        catch (InvalidOperationException)
        {
            // GetString()/GetProperty() su un tipo JSON inatteso (es. "amount" come stringa non numerica).
            return false;
        }
    }

    private static bool TryReadDecimal(JsonElement el, out decimal value)
    {
        switch (el.ValueKind)
        {
            case JsonValueKind.Number when el.TryGetDecimal(out value):
                return true;
            case JsonValueKind.String when decimal.TryParse(el.GetString(), NumberStyles.Number, CultureInfo.InvariantCulture, out value):
                return true;
            default:
                value = 0;
                return false;
        }
    }
}
