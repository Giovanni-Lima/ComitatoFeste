namespace ComitatoFeste.Api.Contracts;

/// <summary>
/// Corpo di <c>POST /api/assistant/ask</c>. <c>From</c>/<c>To</c> (inclusivi, opzionali) limitano la
/// ricerca ai punti di quell'intervallo di giorni (fuso Roma), es. "cosa si è deciso il 12?".
/// <c>History</c>/<c>PinnedPointIds</c> (opzionali, aggiunti per i follow-up) rendono la domanda una
/// conversazione: senza di loro il comportamento resta quello di sempre, una domanda isolata. Lo
/// stato della conversazione lo tiene il client, non il server (nessuna tabella nuova).
/// </summary>
public sealed record AskRequest(
    string? Question, DateOnly? From, DateOnly? To,
    IReadOnlyList<AssistantTurn>? History = null, IReadOnlyList<int>? PinnedPointIds = null);

/// <summary>
/// Un turno già completato della conversazione, come lo rimanda il client. <c>Role</c> è
/// <c>"user"</c> o <c>"assistant"</c>. Le citazioni <c>[n]</c> in un turno <c>assistant</c> si
/// riferiscono alla numerazione di quel turno passato: il server le rimuove prima di passare la
/// storia ai modelli, qualunque cosa mandi il client (vedi <c>AssistantService</c>).
/// </summary>
public sealed record AssistantTurn(string? Role, string? Text);

/// <summary>Un punto del digest su cui si basa la risposta, citato nel testo come <c>[Ref]</c>.</summary>
public sealed record AssistantSourceDto(
    int Ref, int Id, string Date, string Time, string Author, string Type, string Text);

/// <summary>
/// Risposta dell'assistente. <c>Sources</c> contiene solo i punti che il modello ha citato con
/// <c>[n]</c> (vuoto se non ne ha citati, per esempio quando non ha trovato la risposta).
/// <c>ReducedModel</c> è true se ha risposto il modello di backup più piccolo (quota del principale
/// esaurita). <c>Retrieved</c> = quanti punti sono stati passati al modello.
/// </summary>
public sealed record AssistantAnswerDto(
    string Answer, IReadOnlyList<AssistantSourceDto> Sources, string Model, bool ReducedModel, int Retrieved);
