IF OBJECT_ID(N'[__EFMigrationsHistory]') IS NULL
BEGIN
    CREATE TABLE [__EFMigrationsHistory] (
        [MigrationId] nvarchar(150) NOT NULL,
        [ProductVersion] nvarchar(32) NOT NULL,
        CONSTRAINT [PK___EFMigrationsHistory] PRIMARY KEY ([MigrationId])
    );
END;
GO

BEGIN TRANSACTION;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [AiTools] (
        [Id] int NOT NULL IDENTITY,
        [Name] nvarchar(100) NOT NULL,
        [Category] nvarchar(max) NOT NULL,
        [BestFor] nvarchar(max) NOT NULL,
        [HowToUse] nvarchar(max) NOT NULL,
        [PromptExample] nvarchar(max) NOT NULL,
        [Caution] nvarchar(max) NOT NULL,
        [SortOrder] int NOT NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_AiTools] PRIMARY KEY ([Id])
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [InterviewQuestions] (
        [Id] int NOT NULL IDENTITY,
        [Topic] nvarchar(50) NOT NULL,
        [Level] nvarchar(20) NOT NULL,
        [Question] nvarchar(max) NOT NULL,
        [Answer] nvarchar(max) NOT NULL,
        [Tip] nvarchar(max) NOT NULL,
        [SortOrder] int NOT NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_InterviewQuestions] PRIMARY KEY ([Id])
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [Tracks] (
        [Id] int NOT NULL IDENTITY,
        [Slug] nvarchar(50) NOT NULL,
        [Name] nvarchar(100) NOT NULL,
        [Icon] nvarchar(max) NOT NULL,
        [Color] nvarchar(20) NOT NULL,
        [Tagline] nvarchar(max) NOT NULL,
        [Description] nvarchar(max) NOT NULL,
        [SortOrder] int NOT NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_Tracks] PRIMARY KEY ([Id]),
        CONSTRAINT [AK_Tracks_Slug] UNIQUE ([Slug])
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [Users] (
        [Id] int NOT NULL IDENTITY,
        [Name] nvarchar(100) NOT NULL,
        [Email] nvarchar(256) NOT NULL,
        [PasswordHash] nvarchar(200) NOT NULL,
        [Role] nvarchar(20) NOT NULL,
        [IsActive] bit NOT NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_Users] PRIMARY KEY ([Id])
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [Lessons] (
        [Id] int NOT NULL IDENTITY,
        [TrackSlug] nvarchar(50) NOT NULL,
        [Slug] nvarchar(100) NOT NULL,
        [Title] nvarchar(200) NOT NULL,
        [Level] nvarchar(20) NOT NULL,
        [Minutes] int NOT NULL,
        [Summary] nvarchar(1000) NOT NULL,
        [Body] nvarchar(max) NOT NULL,
        [KeyPoints] nvarchar(max) NOT NULL,
        [CodeTitle] nvarchar(max) NOT NULL,
        [Code] nvarchar(max) NOT NULL,
        [Exercise] nvarchar(max) NOT NULL,
        [Tags] nvarchar(max) NOT NULL,
        [SortOrder] int NOT NULL,
        [IsPublished] bit NOT NULL,
        [RowVersion] rowversion NOT NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_Lessons] PRIMARY KEY ([Id]),
        CONSTRAINT [FK_Lessons_Tracks_TrackSlug] FOREIGN KEY ([TrackSlug]) REFERENCES [Tracks] ([Slug]) ON DELETE NO ACTION
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [RefreshTokens] (
        [Id] int NOT NULL IDENTITY,
        [UserId] int NOT NULL,
        [TokenHash] nvarchar(128) NOT NULL,
        [ExpiresAtUtc] datetime2 NOT NULL,
        [RevokedAtUtc] datetime2 NULL,
        [CreatedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_RefreshTokens] PRIMARY KEY ([Id]),
        CONSTRAINT [FK_RefreshTokens_Users_UserId] FOREIGN KEY ([UserId]) REFERENCES [Users] ([Id]) ON DELETE CASCADE
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE TABLE [UserProgress] (
        [UserId] int NOT NULL,
        [LessonId] int NOT NULL,
        [CompletedAtUtc] datetime2 NOT NULL,
        CONSTRAINT [PK_UserProgress] PRIMARY KEY ([UserId], [LessonId]),
        CONSTRAINT [FK_UserProgress_Lessons_LessonId] FOREIGN KEY ([LessonId]) REFERENCES [Lessons] ([Id]) ON DELETE CASCADE,
        CONSTRAINT [FK_UserProgress_Users_UserId] FOREIGN KEY ([UserId]) REFERENCES [Users] ([Id]) ON DELETE CASCADE
    );
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_AiTools_SortOrder] ON [AiTools] ([SortOrder]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_InterviewQuestions_Topic_Level_SortOrder] ON [InterviewQuestions] ([Topic], [Level], [SortOrder]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_Lessons_IsPublished_TrackSlug] ON [Lessons] ([IsPublished], [TrackSlug]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE UNIQUE INDEX [IX_Lessons_Slug] ON [Lessons] ([Slug]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_Lessons_TrackSlug_SortOrder] ON [Lessons] ([TrackSlug], [SortOrder]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE UNIQUE INDEX [IX_RefreshTokens_TokenHash] ON [RefreshTokens] ([TokenHash]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_RefreshTokens_UserId_RevokedAtUtc] ON [RefreshTokens] ([UserId], [RevokedAtUtc]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_Tracks_SortOrder] ON [Tracks] ([SortOrder]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE INDEX [IX_UserProgress_LessonId] ON [UserProgress] ([LessonId]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    CREATE UNIQUE INDEX [IX_Users_Email] ON [Users] ([Email]);
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224121119_InitialCreate'
)
BEGIN
    INSERT INTO [__EFMigrationsHistory] ([MigrationId], [ProductVersion])
    VALUES (N'20261224121119_InitialCreate', N'8.0.8');
END;
GO

COMMIT;
GO

BEGIN TRANSACTION;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    ALTER TABLE [Lessons] ADD [ComparisonJson] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    ALTER TABLE [Lessons] ADD [SectionsJson] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    ALTER TABLE [InterviewQuestions] ADD [Detail] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    ALTER TABLE [InterviewQuestions] ADD [Example] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    ALTER TABLE [InterviewQuestions] ADD [FollowUpsJson] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224135020_DetailedContent'
)
BEGIN
    INSERT INTO [__EFMigrationsHistory] ([MigrationId], [ProductVersion])
    VALUES (N'20261224135020_DetailedContent', N'8.0.8');
END;
GO

COMMIT;
GO

BEGIN TRANSACTION;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224141445_LessonGroup'
)
BEGIN
    ALTER TABLE [Lessons] ADD [LessonGroup] nvarchar(max) NOT NULL DEFAULT N'';
END;
GO

IF NOT EXISTS (
    SELECT * FROM [__EFMigrationsHistory]
    WHERE [MigrationId] = N'20261224141445_LessonGroup'
)
BEGIN
    INSERT INTO [__EFMigrationsHistory] ([MigrationId], [ProductVersion])
    VALUES (N'20261224141445_LessonGroup', N'8.0.8');
END;
GO

COMMIT;
GO

