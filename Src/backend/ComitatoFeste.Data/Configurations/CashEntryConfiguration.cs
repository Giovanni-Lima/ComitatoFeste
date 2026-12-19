using ComitatoFeste.Domain;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ComitatoFeste.Data.Configurations;

public class CashEntryConfiguration : IEntityTypeConfiguration<CashEntry>
{
    public void Configure(EntityTypeBuilder<CashEntry> builder)
    {
        builder.ToTable("CashEntries", t =>
        {
            t.HasCheckConstraint(
                "CK_CashEntries_Kind",
                "\"Kind\" IN ('saldo', 'entrata', 'uscita', 'preventivo', 'budget')");
            t.HasCheckConstraint(
                "CK_CashEntries_Unit",
                "\"Unit\" IN ('totale', 'a persona', 'a pezzo')");
            t.HasCheckConstraint(
                "CK_CashEntries_Status",
                "\"Status\" IS NULL OR \"Status\" IN ('richiesto', 'ricevuto', 'accettato', 'scartato', 'sconosciuto')");
        });

        builder.HasKey(c => c.Id);

        // N:1 con DigestPoint (un punto può citare più cifre): cascade, come gli altri figli del punto.
        builder.HasOne(c => c.DigestPoint)
            .WithMany()
            .HasForeignKey(c => c.DigestPointId)
            .OnDelete(DeleteBehavior.Cascade);

        builder.HasIndex(c => c.DigestPointId);

        builder.Property(c => c.Kind)
            .IsRequired()
            .HasMaxLength(20)
            .HasConversion(
                v => v.ToString().ToLowerInvariant(),
                v => Enum.Parse<CashEntryKind>(v, true));

        builder.Property(c => c.Subject).IsRequired().HasMaxLength(200);
        builder.Property(c => c.EventName).HasMaxLength(200);
        builder.Property(c => c.Counterparty).HasMaxLength(200);

        builder.Property(c => c.Amount).IsRequired().HasColumnType("numeric(12,2)");
        builder.Property(c => c.AmountMax).HasColumnType("numeric(12,2)");

        builder.Property(c => c.IsApproximate).IsRequired().HasDefaultValue(false);

        builder.Property(c => c.Unit)
            .IsRequired()
            .HasMaxLength(20)
            .HasConversion(
                v => v == CashEntryUnit.APersona ? "a persona" : v == CashEntryUnit.APezzo ? "a pezzo" : "totale",
                v => v == "a persona" ? CashEntryUnit.APersona : v == "a pezzo" ? CashEntryUnit.APezzo : CashEntryUnit.Totale)
            .HasDefaultValue(CashEntryUnit.Totale);

        builder.Property(c => c.VatNote).HasMaxLength(200);

        builder.Property(c => c.Status)
            .HasMaxLength(20)
            .HasConversion(
                v => v == null ? null : v.Value.ToString().ToLowerInvariant(),
                v => v == null ? null : Enum.Parse<CashEntryStatus>(v, true));

        builder.Property(c => c.Model).IsRequired().HasMaxLength(60);
        builder.Property(c => c.InputSha256).IsRequired().HasMaxLength(64);
        builder.Property(c => c.ExtractedAt).IsRequired();

        builder.Property(c => c.IsVerified).IsRequired().HasDefaultValue(false);
        builder.Property(c => c.IsHidden).IsRequired().HasDefaultValue(false);
    }
}
