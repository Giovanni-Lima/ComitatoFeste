namespace ComitatoFeste.Api.Contracts;

/// <summary>Una "pagina" della vista Media: gli ultimi N giorni che hanno media.</summary>
public sealed class MediaPageDto
{
    public required IReadOnlyList<DigestPointDto> Items { get; init; }
    /// <summary>Media dell'intero storico (per il riquadro "media scaricati").</summary>
    public int Total { get; init; }
    /// <summary>Giorno più vecchio incluso: va ripassato come <c>before</c> per la pagina successiva.</summary>
    public DateOnly? From { get; init; }
    public bool HasMore { get; init; }
}
