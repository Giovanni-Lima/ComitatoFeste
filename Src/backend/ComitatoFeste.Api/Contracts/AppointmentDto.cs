namespace ComitatoFeste.Api.Contracts;

/// <summary>
/// Un appuntamento/scadenza futura individuata a mano in curatela (vedi CLAUDE.md), sempre
/// riconducibile al punto di origine (<see cref="SourceDigestPointId"/>/<see cref="SourceOccurredAt"/>).
/// </summary>
public sealed record AppointmentDto
{
    public int Id { get; init; }

    /// <summary>Quando si svolge l'evento (fuso Roma, mezzanotte se l'ora non è nota).</summary>
    public DateTimeOffset EventDate { get; init; }

    public required string Label { get; init; }

    public int SourceDigestPointId { get; init; }

    /// <summary>Istante del punto di origine (UTC): per linkare all'Agenda.</summary>
    public DateTimeOffset SourceOccurredAt { get; init; }

    public required string SourceAuthor { get; init; }
}
