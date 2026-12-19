namespace ComitatoFeste.Domain;

/// <summary>
/// Categoria di un punto del digest, corrisponde al campo <c>type</c> del JSON di ingestion.
/// Persistito come stringa minuscola ("decisione" | "proposta" | "domanda" | "media" | "info" |
/// "rumore") con CHECK lato DB.
/// "Proposta" è un'idea/proposta operativa avanzata al gruppo ma non ancora decisa o votata
/// ("potremmo...", "io farei...", "proviamo a..."); diventa "decisione" solo quando il gruppo la
/// conferma. "Rumore" è assegnato dalla classificazione post-trascrizione dei vocali
/// (ComitatoFeste.Transcriber) ai contenuti senza valore informativo (saluti, reazioni, conferme
/// brevi): resta archiviato ma è escluso dalla timeline di default.
/// </summary>
public enum DigestPointType
{
    Decisione,
    Proposta,
    Domanda,
    Media,
    Info,
    Rumore
}

/// <summary>
/// Tipo di file dietro un <see cref="DigestPoint"/> di tipo media (derivato dall'estensione in fase di ingestion).
/// Persistito come stringa minuscola ("foto" | "audio" | "documento") con CHECK lato DB.
/// </summary>
public enum MediaType
{
    Foto,
    Audio,
    Documento
}

/// <summary>
/// Ruolo di accesso di un <see cref="Member"/> al login "casereccio" (vedi AuthService).
/// Persistito come stringa minuscola ("lettore" | "amministratore" | "architetto") con CHECK
/// lato DB. L'ordine conta: <c>TokenAuth</c> confronta i ruoli con <c>&lt;</c>, quindi ogni
/// ruolo ha i permessi di quelli che lo precedono.
/// </summary>
public enum MemberRole
{
    Lettore,
    Amministratore,
    Architetto
}

/// <summary>
/// Natura di un <see cref="CashEntry"/>, persistita come stringa minuscola ("saldo" | "entrata" |
/// "uscita" | "preventivo" | "budget") con CHECK lato DB. "Saldo" è una cifra di cassa disponibile
/// in un dato momento (vedi <see cref="CashEntry.AsOfDate"/>); "entrata"/"uscita" un movimento
/// puntuale legato a un evento; "preventivo" un'offerta/stima richiesta a un fornitore (vedi
/// <see cref="CashEntry.Status"/>); "budget" una cifra stanziata/stimata per una voce, non ancora
/// un movimento reale.
/// </summary>
public enum CashEntryKind
{
    Saldo,
    Entrata,
    Uscita,
    Preventivo,
    Budget
}

/// <summary>
/// Unità a cui si riferisce <see cref="CashEntry.Amount"/>, persistita come stringa minuscola
/// ("totale" | "a persona" | "a pezzo") con CHECK lato DB.
/// </summary>
public enum CashEntryUnit
{
    Totale,
    APersona,
    APezzo
}

/// <summary>
/// Stato di un preventivo (<see cref="CashEntryKind.Preventivo"/>), persistito come stringa
/// minuscola ("richiesto" | "ricevuto" | "accettato" | "scartato" | "sconosciuto") con CHECK lato
/// DB. Non significativo per le altre <see cref="CashEntryKind"/>.
/// </summary>
public enum CashEntryStatus
{
    Richiesto,
    Ricevuto,
    Accettato,
    Scartato,
    Sconosciuto
}
