-- Library Management System, Unit 5 extension. Tested on MariaDB 10.11.
-- Starts from the Unit 4 schema (Books, Members, Loans) and adds Authors.
-- ISBNs are sample values with valid ISBN-13 check digits, not real ones.

DROP DATABASE IF EXISTS library_db;
CREATE DATABASE library_db;
USE library_db;

-- Unit 4 tables, unchanged
CREATE TABLE Books (
    ISBN     CHAR(13)     PRIMARY KEY,
    Title    VARCHAR(200) NOT NULL,
    Author   VARCHAR(100) NOT NULL,
    Genre    VARCHAR(50),
    Quantity INT          NOT NULL DEFAULT 0 CHECK (Quantity >= 0)
);

CREATE TABLE Members (
    MemberID INT          AUTO_INCREMENT PRIMARY KEY,
    Name     VARCHAR(100) NOT NULL,
    Email    VARCHAR(255) NOT NULL UNIQUE,
    Phone    VARCHAR(20)
);

CREATE TABLE Loans (
    LoanID     INT      AUTO_INCREMENT PRIMARY KEY,
    MemberID   INT      NOT NULL,
    ISBN       CHAR(13) NOT NULL,
    LoanDate   DATE     NOT NULL,
    ReturnDate DATE,
    CONSTRAINT fk_loan_member FOREIGN KEY (MemberID)
        REFERENCES Members (MemberID) ON DELETE RESTRICT,
    CONSTRAINT fk_loan_book FOREIGN KEY (ISBN)
        REFERENCES Books (ISBN) ON DELETE RESTRICT,
    CONSTRAINT chk_dates CHECK (ReturnDate IS NULL OR ReturnDate >= LoanDate)
);

-- a. Extend the schema with an Authors table
-- SMALLINT holds any year; the CHECK rejects impossible birth years.
CREATE TABLE Authors (
    AuthorID    INT          AUTO_INCREMENT PRIMARY KEY,
    Name        VARCHAR(100) NOT NULL,
    Nationality VARCHAR(50),
    BirthYear   SMALLINT     CHECK (BirthYear BETWEEN 1000 AND 2026)
);

-- Link each book to its author with a foreign key. The Author text
-- column from Unit 4 stays, so names survive if Authors is dropped.
ALTER TABLE Books
    ADD COLUMN AuthorID INT NULL AFTER Author,
    ADD CONSTRAINT fk_book_author FOREIGN KEY (AuthorID)
        REFERENCES Authors (AuthorID);

-- b. Sample data: 5 authors, 10 books, 20 members, 8 loans
INSERT INTO Authors
    (Name, Nationality, BirthYear) VALUES
    ('Chinua Achebe', 'Nigerian', 1930),
    ('Ngugi wa Thiong''o', 'Kenyan', 1938),
    ('Chimamanda Ngozi Adichie', 'Nigerian', 1977),
    ('Jane Austen', 'British', 1775),
    ('George Orwell', 'British', 1903);

INSERT INTO Books
    (ISBN, Title, Author, AuthorID, Genre, Quantity) VALUES
    ('9780000001016', 'Things Fall Apart',
        'Chinua Achebe', 1, 'Fiction', 5),
    ('9780000001023', 'Arrow of God',
        'Chinua Achebe', 1, 'Fiction', 2),
    ('9780000002013', 'Weep Not, Child',
        'Ngugi wa Thiong''o', 2, 'Fiction', 4),
    ('9780000002020', 'A Grain of Wheat',
        'Ngugi wa Thiong''o', 2, 'Fiction', 3),
    ('9780000003010', 'Purple Hibiscus',
        'Chimamanda Ngozi Adichie', 3, 'Fiction', 3),
    ('9780000003027', 'Half of a Yellow Sun',
        'Chimamanda Ngozi Adichie', 3, 'Historical', 2),
    ('9780000004017', 'Pride and Prejudice',
        'Jane Austen', 4, 'Classic', 4),
    ('9780000004024', 'Emma',
        'Jane Austen', 4, 'Classic', 2),
    ('9780000005014', 'Nineteen Eighty-Four',
        'George Orwell', 5, 'Dystopian', 6),
    ('9780000005021', 'Animal Farm',
        'George Orwell', 5, 'Satire', 5);

INSERT INTO Members (Name, Email, Phone) VALUES
    ('Amina Otieno', 'amina.otieno@example.com', '+254700111201'),
    ('Brian Mwangi', 'brian.mwangi@example.com', '+254700111202'),
    ('Chloe Wanjiru', 'chloe.wanjiru@example.com', '+254700111203'),
    ('David Kiprop', 'david.kiprop@example.com', '+254700111204'),
    ('Esther Achieng', 'esther.achieng@example.com', '+254700111205'),
    ('Felix Mutua', 'felix.mutua@example.com', '+254700111206'),
    ('Grace Njeri', 'grace.njeri@example.com', '+254700111207'),
    ('Hassan Abdi', 'hassan.abdi@example.com', '+254700111208'),
    ('Irene Chebet', 'irene.chebet@example.com', '+254700111209'),
    ('James Ouma', 'james.ouma@example.com', '+254700111210'),
    ('Kevin Kamau', 'kevin.kamau@example.com', '+254700111211'),
    ('Lucy Wambui', 'lucy.wambui@example.com', '+254700111212'),
    ('Moses Kiptoo', 'moses.kiptoo@example.com', '+254700111213'),
    ('Nancy Akinyi', 'nancy.akinyi@example.com', '+254700111214'),
    ('Peter Njoroge', 'peter.njoroge@example.com', '+254700111215'),
    ('Rose Nduta', 'rose.nduta@example.com', '+254700111216'),
    ('Samuel Langat', 'samuel.langat@example.com', '+254700111217'),
    ('Tabitha Muthoni', 'tabitha.muthoni@example.com', '+254700111218'),
    ('Victor Odhiambo', 'victor.odhiambo@example.com', '+254700111219'),
    ('Winnie Jeptoo', 'winnie.jeptoo@example.com', '+254700111220');

-- Amina borrows Things Fall Apart twice, which is why query c uses DISTINCT.
INSERT INTO Loans
    (MemberID, ISBN, LoanDate, ReturnDate) VALUES
    (1, '9780000001016', '2026-10-05', '2026-10-19'),
    (4, '9780000001016', '2026-11-02', '2026-11-16'),
    (9, '9780000001016', '2026-11-20', NULL),
    (1, '9780000001016', '2026-12-01', NULL),
    (2, '9780000002013', '2026-11-10', '2026-11-24'),
    (5, '9780000005014', '2026-11-15', NULL),
    (12, '9780000003010', '2026-12-03', NULL),
    (17, '9780000004017', '2026-12-05', NULL);

SELECT 'Authors' AS TableName, COUNT(*) AS RecordCount
FROM Authors
UNION ALL SELECT 'Books', COUNT(*) FROM Books
UNION ALL SELECT 'Members', COUNT(*) FROM Members
UNION ALL SELECT 'Loans', COUNT(*) FROM Loans;

SELECT * FROM Authors;
SELECT ISBN, Title, AuthorID, Genre, Quantity FROM Books;
SELECT * FROM Members;

-- c1. Retrieve all books written by a specific author
SELECT b.ISBN, b.Title, b.Genre, b.Quantity
FROM   Books AS b
JOIN   Authors AS a ON a.AuthorID = b.AuthorID
WHERE  a.Name = 'Chinua Achebe'
ORDER  BY b.Title;

-- c2. Drop the Authors table
-- The first attempt fails because Books still references Authors.
DROP TABLE Authors;

-- Remove the foreign key and link column first, then drop the table.
ALTER TABLE Books
    DROP FOREIGN KEY fk_book_author,
    DROP COLUMN AuthorID;

DROP TABLE Authors;

SHOW TABLES;

-- c3. Names of all members who borrowed a specific book
SELECT DISTINCT m.MemberID, m.Name
FROM   Members AS m
JOIN   Loans AS l ON l.MemberID = m.MemberID
JOIN   Books AS b ON b.ISBN = l.ISBN
WHERE  b.Title = 'Things Fall Apart'
ORDER  BY m.Name;

-- c4. Add MembershipType to Members
-- Existing rows receive the default; the CHECK limits allowed values.
ALTER TABLE Members
    ADD COLUMN MembershipType VARCHAR(10) NOT NULL
        DEFAULT 'Standard' AFTER Phone,
    ADD CONSTRAINT chk_membership
        CHECK (MembershipType IN ('Standard', 'Student', 'Premium'));

DESCRIBE Members;

UPDATE Members SET MembershipType = 'Student'
WHERE  MemberID IN (3, 9, 14);

SELECT MembershipType, COUNT(*) AS Members
FROM   Members
GROUP  BY MembershipType;
