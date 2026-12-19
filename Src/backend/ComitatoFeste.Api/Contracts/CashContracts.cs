namespace ComitatoFeste.Api.Contracts;

/// <summary>
/// Una cifra di denaro estratta da un punto del digest (vedi <c>ComitatoFeste.CashExtractor</c>),
/// come esposta dalla API. Non è contabilità ufficiale: è materiale grezzo, sempre riconducibile
/// al punto di origine (<see cref="DigestPointId"/>/<see cref="OccurredAt"/>).
/// </summary>
public sealed record CashEntryDto
{
    public int Id { get; init; }

    public int DigestPointId { get; init; }

    /// <summary>Istante del punto di origine (UTC): per linkare all'Agenda.</summary>
    public DateTimeOffset OccurredAt { get; init; }

    public required string Author { get; init; }

    /// <summary>saldo | entrata | uscita | preventivo | budget</summary>
    public required string Kind { get; init; }

    public required string Subject { get; init; }

    public string? EventName { get; init; }

    public string? Counterparty { get; init; }

    public decimal Amount { get; init; }

    /// <summary>Estremo superiore se il testo di origine indica un intervallo.</summary>
    public decimal? AmountMax { get; init; }

    public bool IsApproximate { get; init; }

    /// <summary>totale | a persona | a pezzo</summary>
    public required string Unit { get; init; }

    public string? VatNote { get; init; }

    /// <summary>Significativo solo per Kind "preventivo": richiesto | ricevuto | accettato | scartato | sconosciuto</summary>
    public string? Status { get; init; }

    /// <summary>Significativo solo per Kind "saldo".</summary>
    public DateOnly? AsOfDate { get; init; }

    public bool IsVerified { get; init; }

    /// <summary>Presente solo quando la richiesta la include esplicitamente (admin, vedi <c>includeHidden</c>).</summary>
    public bool IsHidden { get; init; }
}

/// <summary>
/// Body di <c>PUT /api/cash/entries/{id}/correct</c>: sostituzione completa dei campi
/// dell'estrazione (semantica PUT, non patch parziale — il frontend rimanda sempre tutto il
/// form). <see cref="Kind"/>/<see cref="Subject"/>/<see cref="Amount"/>/<see cref="Unit"/> sono
/// obbligatori, gli altri possono essere <c>null</c> per svuotarli esplicitamente.
/// </summary>
public sealed record CorrectCashEntryRequest
{
    public required string Kind { get; init; }
    public required string Subject { get; init; }
    public string? EventName { get; init; }
    public string? Counterparty { get; init; }
    public required decimal Amount { get; init; }
    public decimal? AmountMax { get; init; }
    public bool IsApproximate { get; init; }
    public required string Unit { get; init; }
    public string? VatNote { get; init; }
    public string? Status { get; init; }
    public DateOnly? AsOfDate { get; init; }
}

/// <summary>Risposta di <c>GET /api/cash/summary</c>: prospetto calcolato lato server.</summary>
public sealed record CashSummaryDto
{
    /// <summary>Ultimo saldo noto (il punto "saldo" più recente per data di riferimento), se presente.</summary>
    public CashEntryDto? LastBalance { get; init; }

    /// <summary>Entrate/uscite/netto per evento (un gruppo "Senza evento" per quelle senza EventName).</summary>
    public required IReadOnlyList<CashEventTotalsDto> ByEvent { get; init; }

    /// <summary>Preventivi raggruppati per soggetto.</summary>
    public required IReadOnlyList<CashPreventivoGroupDto> Preventivi { get; init; }

    /// <summary>Voci di budget (informative: non sommate in ByEvent, non sono movimenti reali).</summary>
    public required IReadOnlyList<CashEntryDto> Budget { get; init; }
}

public sealed record CashEventTotalsDto
{
    /// <summary>Null per i movimenti senza evento associato.</summary>
    public string? EventName { get; init; }

    public decimal Entrate { get; init; }

    public decimal Uscite { get; init; }

    public decimal Netto { get; init; }

    public required IReadOnlyList<CashEntryDto> Entries { get; init; }
}

public sealed record CashPreventivoGroupDto
{
    public required string Subject { get; init; }

    public required IReadOnlyList<CashEntryDto> Entries { get; init; }
}
