namespace ComitatoFeste.Api.Services;

/// <summary>
/// Un turno di conversazione passato a un modello multi-turno (<see cref="GeminiChatClient"/>,
/// <see cref="GroqRecapClient"/>). <c>Role</c> è <c>"user"</c> o <c>"assistant"</c> (convenzione
/// OpenAI); <see cref="GeminiChatClient"/> lo traduce internamente in <c>"model"</c> dove serve.
/// </summary>
public readonly record struct ChatTurn(string Role, string Text);
