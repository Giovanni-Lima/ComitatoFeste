namespace ComitatoFeste.Domain;

/// <summary>
/// Una cifra di denaro estratta automaticamente dal testo di un <see cref="DigestPoint"/>
/// (preventivi, rendiconti di cassa, bilanci di eventi) da <c>ComitatoFeste.CashExtractor</c>.
/// Relazione N:1 con <see cref="DigestPoint"/> (un punto può citare più cifre), tabella separata
/// come gli embedding. Non è contabilità ufficiale: è materiale grezzo per un prospetto di massima,
/// sempre riconducibile al punto di origine.
/// </summary>
public class CashEntry
{
    public int Id { get; set; }

    public int DigestPointId { get; set; }
    public DigestPoint DigestPoint { get; set; } = null!;

    public CashEntryKind Kind { get; set; }

    /// <summary>Di cosa parla la cifra (es. "bibite", "affitto palco", "premio tombolata").</summary>
    public string Subject { get; set; } = null!;

    /// <summary>Evento/iniziativa collegata, se individuabile (es. "Festa di Sant'Antonio").</summary>
    public string? EventName { get; set; }

    /// <summary>Controparte del movimento, se nominata (fornitore, persona, ente).</summary>
    public string? Counterparty { get; set; }

    /// <summary>Importo in EUR. Per un intervallo ("tra 200 e 300") è l'estremo inferiore.</summary>
    public decimal Amount { get; set; }

    /// <summary>Estremo superiore dell'intervallo, se il testo ne indica uno; altrimenti null.</summary>
    public decimal? AmountMax { get; set; }

    /// <summary>Il testo marca la cifra come stima/circa ("circa 200€", "una cinquantina di euro").</summary>
    public bool IsApproximate { get; set; }

    public CashEntryUnit Unit { get; set; } = CashEntryUnit.Totale;

    /// <summary>Annotazione IVA letta nel testo (es. "IVA esclusa"), se presente.</summary>
    public string? VatNote { get; set; }

    /// <summary>Significativo solo per <see cref="CashEntryKind.Preventivo"/>.</summary>
    public CashEntryStatus? Status { get; set; }

    /// <summary>Data a cui si riferisce un <see cref="CashEntryKind.Saldo"/>, se indicata nel testo.</summary>
    public DateOnly? AsOfDate { get; set; }

    /// <summary>Modello che ha prodotto l'estrazione: se cambia, va ricalcolata.</summary>
    public string Model { get; set; } = null!;

    /// <summary>
    /// SHA-256 esadecimale del testo del punto di origine al momento dell'estrazione: se il punto
    /// cambia testo (es. il Transcriber riscrive un vocale), l'hash non fa più match e il punto
    /// viene ri-estratto — a meno che non sia protetto da <see cref="IsVerified"/>/<see cref="IsHidden"/>.
    /// </summary>
    public string InputSha256 { get; set; } = null!;

    public DateTimeOffset ExtractedAt { get; set; }

    /// <summary>
    /// Corretta a mano da un admin: la ri-estrazione non la tocca più, anche se il punto di
    /// origine cambia testo.
    /// </summary>
    public bool IsVerified { get; set; }

    /// <summary>
    /// Nascosta a mano da un admin (falso positivo, voce irrilevante): non va mai ri-estratta per
    /// lo stesso punto, anche se il testo cambia o si forza una ri-estrazione.
    /// </summary>
    public bool IsHidden { get; set; }
}
