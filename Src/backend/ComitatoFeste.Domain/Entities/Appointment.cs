namespace ComitatoFeste.Domain;

/// <summary>
/// Un appuntamento/scadenza futura individuato a mano in fase di curatela del digest (mai
/// estratto automaticamente via LLM — stessa scelta già fatta per Cassa dopo l'esperienza del
/// <c>CashExtractor</c>, vedi CLAUDE.md). Relazione N:1 con <see cref="DigestPoint"/> (un punto
/// può citare più di un appuntamento), sempre riconducibile al punto di origine.
/// </summary>
public class Appointment
{
    public int Id { get; set; }

    public int DigestPointId { get; set; }
    public DigestPoint DigestPoint { get; set; } = null!;

    /// <summary>Quando si svolge l'evento (fuso Roma, mezzanotte se non si conosce l'ora esatta).</summary>
    public DateTimeOffset EventDate { get; set; }

    /// <summary>Descrizione breve dell'appuntamento (es. "Tombolata", "Riunione in sede, ore 21:00").</summary>
    public string Label { get; set; } = null!;

    public DateTimeOffset CreatedAt { get; set; }
}
