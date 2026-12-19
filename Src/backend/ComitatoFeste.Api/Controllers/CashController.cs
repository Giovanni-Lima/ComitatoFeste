using ComitatoFeste.Api.Contracts;
using ComitatoFeste.Api.Filters;
using ComitatoFeste.Api.Services;
using ComitatoFeste.Data;
using ComitatoFeste.Domain;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace ComitatoFeste.Api.Controllers;

/// <summary>
/// Cifre di denaro estratte automaticamente dai punti del digest (vedi
/// <c>ComitatoFeste.CashExtractor</c>): non è contabilità ufficiale, è un prospetto di massima
/// sempre riconducibile ai punti di origine. Visibile a tutti i membri; le correzioni
/// (<see cref="Correct"/>/<see cref="Hide"/>/<see cref="Restore"/>) sono riservate agli admin.
/// </summary>
[ApiController]
[Route("api/cash")]
[TokenAuth]
public sealed class CashController : ControllerBase
{
    private readonly ComitatoFesteDbContext _db;
    private readonly AuthService _auth;

    public CashController(ComitatoFesteDbContext db, AuthService auth)
    {
        _db = db;
        _auth = auth;
    }

    /// <summary>
    /// Elenco delle voci (vista pulita: niente nascoste). Filtri opzionali: <c>kind</c>,
    /// <c>eventName</c> (esatto), <c>subject</c> (contiene, case-insensitive), <c>from</c>/<c>to</c>
    /// (yyyy-MM-dd, inclusivi, sul giorno del punto di origine). <c>includeHidden=true</c> include
    /// anche le voci nascoste, ma solo per gli amministratori (ignorato altrimenti).
    /// </summary>
    [HttpGet("entries")]
    public async Task<ActionResult<IReadOnlyList<CashEntryDto>>> GetEntries(
        [FromQuery] string? kind, [FromQuery] string? eventName, [FromQuery] string? subject,
        [FromQuery] DateOnly? from, [FromQuery] DateOnly? to, [FromQuery] bool includeHidden, CancellationToken ct)
    {
        CashEntryKind? kindFilter = null;
        if (!string.IsNullOrWhiteSpace(kind))
        {
            if (!TryParseKind(kind, out var parsed))
                return BadRequest($"Valore 'kind' non valido: '{kind}'. Ammessi: saldo, entrata, uscita, preventivo, budget.");
            kindFilter = parsed;
        }

        if (from is not null && to is not null && from > to)
            return BadRequest("'from' non può essere successivo a 'to'.");

        var query = BaseQuery(includeHidden && IsAdmin());

        if (kindFilter is not null)
            query = query.Where(c => c.Kind == kindFilter);
        if (!string.IsNullOrWhiteSpace(eventName))
            query = query.Where(c => c.EventName == eventName);
        if (!string.IsNullOrWhiteSpace(subject))
            query = query.Where(c => EF.Functions.ILike(c.Subject, $"%{subject}%"));
        if (from is not null)
        {
            var (startUtc, _) = RomeTime.DayRangeUtc(from.Value);
            query = query.Where(c => c.DigestPoint.OccurredAt >= startUtc);
        }
        if (to is not null)
        {
            var (_, endUtc) = RomeTime.DayRangeUtc(to.Value);
            query = query.Where(c => c.DigestPoint.OccurredAt < endUtc);
        }

        var rows = await ProjectAsync(query.OrderByDescending(c => c.DigestPoint.OccurredAt).ThenByDescending(c => c.Id), ct);
        return Ok(rows);
    }

    /// <summary>
    /// Prospetto calcolato lato server: ultimo saldo noto, entrate/uscite/netto per evento
    /// (raggruppamento "Senza evento" per i movimenti senza <c>eventName</c>), preventivi
    /// raggruppati per soggetto, voci di budget a parte (informative, non sommate).
    /// </summary>
    [HttpGet("summary")]
    public async Task<ActionResult<CashSummaryDto>> GetSummary(CancellationToken ct)
    {
        var rows = await ProjectAsync(BaseQuery(includeHidden: false), ct);

        var lastBalance = rows
            .Where(r => r.Kind == "saldo")
            .OrderByDescending(r => r.AsOfDate ?? DateOnly.FromDateTime(TimeZoneInfo.ConvertTime(r.OccurredAt, RomeTime.Zone).DateTime))
            .ThenByDescending(r => r.OccurredAt)
            .FirstOrDefault();

        var byEvent = rows
            .Where(r => r.Kind is "entrata" or "uscita")
            .GroupBy(r => r.EventName)
            .Select(g => new CashEventTotalsDto
            {
                EventName = g.Key,
                Entrate = g.Where(r => r.Kind == "entrata").Sum(r => r.Amount),
                Uscite = g.Where(r => r.Kind == "uscita").Sum(r => r.Amount),
                Netto = g.Where(r => r.Kind == "entrata").Sum(r => r.Amount) - g.Where(r => r.Kind == "uscita").Sum(r => r.Amount),
                Entries = g.OrderByDescending(r => r.OccurredAt).ToList(),
            })
            .OrderByDescending(e => e.EventName is null ? DateTimeOffset.MinValue : e.Entries.Max(x => x.OccurredAt))
            .ToList();

        var preventivi = rows
            .Where(r => r.Kind == "preventivo")
            .GroupBy(r => r.Subject)
            .Select(g => new CashPreventivoGroupDto
            {
                Subject = g.Key,
                Entries = g.OrderByDescending(r => r.OccurredAt).ToList(),
            })
            .OrderBy(g => g.Subject, StringComparer.OrdinalIgnoreCase)
            .ToList();

        var budget = rows.Where(r => r.Kind == "budget").OrderByDescending(r => r.OccurredAt).ToList();

        return Ok(new CashSummaryDto
        {
            LastBalance = lastBalance,
            ByEvent = byEvent,
            Preventivi = preventivi,
            Budget = budget,
        });
    }

    /// <summary>
    /// Corregge a mano una voce: i campi passati sovrascrivono quelli estratti, marca
    /// <see cref="CashEntry.IsVerified"/> così la ri-estrazione non la tocca più. Riservato agli
    /// amministratori.
    /// </summary>
    [HttpPut("entries/{id:int}/correct")]
    [TokenAuth(MemberRole.Amministratore)]
    public async Task<ActionResult<CashEntryDto>> Correct(int id, [FromBody] CorrectCashEntryRequest req, CancellationToken ct)
    {
        var entry = await _db.CashEntries.FindAsync(new object[] { id }, ct);
        if (entry is null)
            return NotFound();

        if (string.IsNullOrWhiteSpace(req.Subject))
            return BadRequest("'subject' non può essere vuoto.");
        if (!TryParseKind(req.Kind, out var kind))
            return BadRequest($"Valore 'kind' non valido: '{req.Kind}'. Ammessi: saldo, entrata, uscita, preventivo, budget.");
        if (!TryParseUnit(req.Unit, out var unit))
            return BadRequest($"Valore 'unit' non valido: '{req.Unit}'. Ammessi: totale, a persona, a pezzo.");
        CashEntryStatus? status = null;
        if (!string.IsNullOrWhiteSpace(req.Status))
        {
            if (!TryParseStatus(req.Status, out var parsedStatus))
                return BadRequest($"Valore 'status' non valido: '{req.Status}'.");
            status = parsedStatus;
        }

        entry.Kind = kind;
        entry.Subject = req.Subject.Trim();
        entry.EventName = string.IsNullOrWhiteSpace(req.EventName) ? null : req.EventName.Trim();
        entry.Counterparty = string.IsNullOrWhiteSpace(req.Counterparty) ? null : req.Counterparty.Trim();
        entry.Amount = req.Amount;
        entry.AmountMax = req.AmountMax is null or <= 0m ? null : req.AmountMax;
        entry.IsApproximate = req.IsApproximate;
        entry.Unit = unit;
        entry.VatNote = string.IsNullOrWhiteSpace(req.VatNote) ? null : req.VatNote.Trim();
        entry.Status = status;
        entry.AsOfDate = req.AsOfDate == default ? null : req.AsOfDate;
        entry.IsVerified = true;

        await _db.SaveChangesAsync(ct);

        var dto = await ProjectAsync(_db.CashEntries.Where(c => c.Id == id), ct);
        return Ok(dto[0]);
    }

    /// <summary>
    /// Nasconde una voce (falso positivo, non rilevante): non compare più nelle liste, e la
    /// ri-estrazione non la fa mai ricomparire per lo stesso punto. Riservato agli amministratori.
    /// </summary>
    [HttpPut("entries/{id:int}/hide")]
    [TokenAuth(MemberRole.Amministratore)]
    public async Task<IActionResult> Hide(int id, CancellationToken ct)
    {
        var entry = await _db.CashEntries.FindAsync(new object[] { id }, ct);
        if (entry is null)
            return NotFound();

        entry.IsHidden = true;
        await _db.SaveChangesAsync(ct);
        return Ok(new { id = entry.Id, isHidden = entry.IsHidden });
    }

    /// <summary>Ripristina una voce nascosta. Riservato agli amministratori.</summary>
    [HttpPut("entries/{id:int}/restore")]
    [TokenAuth(MemberRole.Amministratore)]
    public async Task<IActionResult> Restore(int id, CancellationToken ct)
    {
        var entry = await _db.CashEntries.FindAsync(new object[] { id }, ct);
        if (entry is null)
            return NotFound();

        entry.IsHidden = false;
        await _db.SaveChangesAsync(ct);
        return Ok(new { id = entry.Id, isHidden = entry.IsHidden });
    }

    private IQueryable<CashEntry> BaseQuery(bool includeHidden) =>
        includeHidden ? _db.CashEntries.AsQueryable() : _db.CashEntries.Where(c => !c.IsHidden);

    private async Task<List<CashEntryDto>> ProjectAsync(IQueryable<CashEntry> query, CancellationToken ct)
    {
        var rows = await query
            .Select(c => new
            {
                c.Id,
                c.DigestPointId,
                c.DigestPoint.OccurredAt,
                Author = c.DigestPoint.Member.DisplayName,
                c.Kind,
                c.Subject,
                c.EventName,
                c.Counterparty,
                c.Amount,
                c.AmountMax,
                c.IsApproximate,
                c.Unit,
                c.VatNote,
                c.Status,
                c.AsOfDate,
                c.IsVerified,
                c.IsHidden,
            })
            .ToListAsync(ct);

        return rows.Select(r => new CashEntryDto
        {
            Id = r.Id,
            DigestPointId = r.DigestPointId,
            OccurredAt = r.OccurredAt,
            Author = r.Author,
            Kind = r.Kind.ToString().ToLowerInvariant(),
            Subject = r.Subject,
            EventName = r.EventName,
            Counterparty = r.Counterparty,
            Amount = r.Amount,
            AmountMax = r.AmountMax,
            IsApproximate = r.IsApproximate,
            Unit = r.Unit == CashEntryUnit.APersona ? "a persona" : r.Unit == CashEntryUnit.APezzo ? "a pezzo" : "totale",
            VatNote = r.VatNote,
            Status = r.Status?.ToString().ToLowerInvariant(),
            AsOfDate = r.AsOfDate,
            IsVerified = r.IsVerified,
            IsHidden = r.IsHidden,
        }).ToList();
    }

    private static bool TryParseKind(string value, out CashEntryKind kind) =>
        Enum.TryParse(value, true, out kind);

    private static bool TryParseUnit(string value, out CashEntryUnit unit)
    {
        switch (value.Trim().ToLowerInvariant())
        {
            case "totale": unit = CashEntryUnit.Totale; return true;
            case "a persona": unit = CashEntryUnit.APersona; return true;
            case "a pezzo": unit = CashEntryUnit.APezzo; return true;
            default: unit = default; return false;
        }
    }

    private static bool TryParseStatus(string value, out CashEntryStatus status) =>
        Enum.TryParse(value, true, out status);

    /// <summary>true per gli admin e, come nel resto dell'API, quando il login è disattivato (ambiente locale fidato).</summary>
    private bool IsAdmin()
    {
        var header = Request.Headers.Authorization.ToString();
        var token = header.StartsWith("Bearer ", StringComparison.OrdinalIgnoreCase) ? header["Bearer ".Length..].Trim() : null;
        var principal = _auth.ValidatePrincipal(token);
        return principal is null || principal.Role >= MemberRole.Amministratore;
    }
}
