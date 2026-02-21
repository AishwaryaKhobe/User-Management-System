-- 1. Create the Database safely
-- We check if it exists BEFORE running any CREATE commands
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'user_management_system')
BEGIN
    CREATE DATABASE user_management_system;
    PRINT 'Database created successfully.';
END
ELSE
BEGIN
    PRINT 'Database already exists. Skipping creation.';
END
GO

-- 2. Switch to the Database
USE user_management_system;
GO

-- 3. Create the Table
-- OBJECT_ID checks if the table 'users' exists in the 'dbo' schema
IF OBJECT_ID('dbo.users', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.users (
        id INT IDENTITY(1,1) PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        created_at DATETIME DEFAULT GETDATE(),
        updated_at DATETIME DEFAULT GETDATE()
    );
    PRINT 'Table created successfully.';
END
ELSE
BEGIN
    PRINT 'Table already exists.';
END
GO

-- 4. Create the Index
IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name = 'idx_username' AND object_id = OBJECT_ID('dbo.users'))
BEGIN
    CREATE INDEX idx_username ON dbo.users(username);
    PRINT 'Index created successfully.';
END
GO

-- 5. Verify Structure
EXEC sp_help 'dbo.users';