
-- SocialDB
-- Relational databases, tables, and relationships

USE SocialDB;


-- Create the users table
CREATE TABLE IF NOT EXISTS Users (
    UserId INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(100) NOT NULL,
    LastName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    DateCreated DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- Create the images table
CREATE TABLE IF NOT EXISTS Images (
    ImageId INT AUTO_INCREMENT PRIMARY KEY,
    ImageURL VARCHAR(250) NOT NULL,
    Date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- Create the posts table
CREATE TABLE IF NOT EXISTS Posts (
    PostId INT AUTO_INCREMENT PRIMARY KEY,
    UserId INT NOT NULL,
    PostText VARCHAR(500) NOT NULL,
    ImageId INT,
    Date DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (UserId)
        REFERENCES Users(UserId)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


-- Create the friends table
CREATE TABLE IF NOT EXISTS Users_Friends (
    Id INT AUTO_INCREMENT PRIMARY KEY,
    UserId_1 INT NOT NULL,
    UserId_2 INT NOT NULL,
    Date DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (UserId_1)
        REFERENCES Users(UserId)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (UserId_2)
        REFERENCES Users(UserId)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


-- Display all tables
SELECT TABLE_NAME
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = 'SocialDB'
ORDER BY TABLE_NAME;