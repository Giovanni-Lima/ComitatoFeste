using ComitatoFeste.Domain;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ComitatoFeste.Data.Configurations;

public class AppointmentConfiguration : IEntityTypeConfiguration<Appointment>
{
    public void Configure(EntityTypeBuilder<Appointment> builder)
    {
        builder.ToTable("Appointments");

        builder.HasKey(a => a.Id);

        // N:1 con DigestPoint (un punto può citare più appuntamenti): cascade, come CashEntries.
        builder.HasOne(a => a.DigestPoint)
            .WithMany()
            .HasForeignKey(a => a.DigestPointId)
            .OnDelete(DeleteBehavior.Cascade);

        builder.HasIndex(a => a.DigestPointId);
        builder.HasIndex(a => a.EventDate);

        builder.Property(a => a.Label).IsRequired().HasMaxLength(200);
        builder.Property(a => a.EventDate).IsRequired();
        builder.Property(a => a.CreatedAt).IsRequired();
    }
}
