using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace DevAcademy.Infrastructure.Persistence.Migrations
{
    /// <inheritdoc />
    public partial class LessonGroup : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.AddColumn<string>(
                name: "LessonGroup",
                table: "Lessons",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropColumn(
                name: "LessonGroup",
                table: "Lessons");
        }
    }
}
