using ComitatoFeste.Api.Contracts;
using ComitatoFeste.Api.Filters;
using ComitatoFeste.Data;
using ComitatoFeste.Domain;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace ComitatoFeste.Api.Controllers;

/// <summary>
/// Appuntamenti/scadenze future individuate a mano in fase di curatela del digest (mai estratti
/// automaticamente via LLM — vedi CLAUDE.md). Visibile a tutti i membri, come Æsir e Cassa.
/// </summary>
[ApiController]
[Route("api/appointments")]
[TokenAuth]
public sealed class AppointmentsController : ControllerBase
{
    private readonly ComitatoFesteDbContext _db;

    public AppointmentsController(ComitatoFesteDbContext db)
    {
        _db = db;
    }

    /// <summary>
    /// Prossimi appuntamenti (<c>EventDate</c> da oggi, fuso Roma, in poi), ordinati per data.
    /// </summary>
    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<AppointmentDto>>> GetUpcoming(CancellationToken ct)
    {
        var today = DateOnly.FromDateTime(TimeZoneInfo.ConvertTime(DateTimeOffset.UtcNow, RomeTime.Zone).DateTime);
        var (startUtc, _) = RomeTime.DayRangeUtc(today);

        var rows = await _db.Appointments
            .Where(a => a.EventDate >= startUtc)
            .OrderBy(a => a.EventDate)
            .ThenBy(a => a.Id)
            .Select(a => new AppointmentDto
            {
                Id = a.Id,
                EventDate = a.EventDate,
                Label = a.Label,
                SourceDigestPointId = a.DigestPointId,
                SourceOccurredAt = a.DigestPoint.OccurredAt,
                SourceAuthor = a.DigestPoint.Member.DisplayName,
            })
            .ToListAsync(ct);

        return Ok(rows);
    }
}
