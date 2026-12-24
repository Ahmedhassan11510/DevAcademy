using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace DevAcademy.Infrastructure.Persistence.Migrations
{
    /// <inheritdoc />
    public partial class DetailedContent : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.AddColumn<string>(
                name: "ComparisonJson",
                table: "Lessons",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");

            migrationBuilder.AddColumn<string>(
                name: "SectionsJson",
                table: "Lessons",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");

            migrationBuilder.AddColumn<string>(
                name: "Detail",
                table: "InterviewQuestions",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");

            migrationBuilder.AddColumn<string>(
                name: "Example",
                table: "InterviewQuestions",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");

            migrationBuilder.AddColumn<string>(
                name: "FollowUpsJson",
                table: "InterviewQuestions",
                type: "nvarchar(max)",
                nullable: false,
                defaultValue: "");
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropColumn(
                name: "ComparisonJson",
                table: "Lessons");

            migrationBuilder.DropColumn(
                name: "SectionsJson",
                table: "Lessons");

            migrationBuilder.DropColumn(
                name: "Detail",
                table: "InterviewQuestions");

            migrationBuilder.DropColumn(
                name: "Example",
                table: "InterviewQuestions");

            migrationBuilder.DropColumn(
                name: "FollowUpsJson",
                table: "InterviewQuestions");
        }
    }
}
