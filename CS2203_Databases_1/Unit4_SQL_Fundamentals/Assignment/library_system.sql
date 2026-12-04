-- Library Management System, tested on MariaDB 10.11 (MySQL compatible)
-- Schema overview:
--   Books (ISBN PK): one row per title; Quantity = copies on the shelf
--   Members (MemberID PK): one row per borrower; Email is unique
--   Loans (LoanID PK): one row per borrowing; MemberID and ISBN are
--   foreign keys, so Loans links Members and Books (many-to-many)
--   without repeating their details (3NF).

-- Recreate the database so the script can be re-run cleanly.
DROP DATABASE IF EXISTS library_db;
CREATE DATABASE library_db;
USE library_db;

-- 1. DDL: create the tables
-- ISBN-13 is a natural key; CHECK blocks negative stock.
CREATE TABLE Books (
    ISBN     CHAR(13)     PRIMARY KEY,
    Title    VARCHAR(200) NOT NULL,
    Author   VARCHAR(100) NOT NULL,
    Genre    VARCHAR(50),
    Quantity INT          NOT NULL DEFAULT 0 CHECK (Quantity >= 0)
);

-- MemberID is generated; Phone is text to keep "+" and leading zeros.
CREATE TABLE Members (
    MemberID INT          AUTO_INCREMENT PRIMARY KEY,
    Name     VARCHAR(100) NOT NULL,
    Email    VARCHAR(255) NOT NULL UNIQUE,
    Phone    VARCHAR(20)
);

-- Foreign keys enforce referential integrity; RESTRICT protects loan
-- history; ReturnDate is NULL until the book comes back.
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

-- 2. DML: insert sample records
-- Four books in the catalogue.
INSERT INTO Books (ISBN, Title, Author, Genre, Quantity) VALUES
    ('9780135928615', 'Computer Networking: A Top-Down Approach', 'James Kurose', 'Computer Science', 3),
    ('9780262046305', 'Introduction to Algorithms', 'Thomas Cormen', 'Computer Science', 2),
    ('9780439708180', 'Harry Potter and the Sorcerer''s Stone', 'J. K. Rowling', 'Fantasy', 5),
    ('9780141439518', 'Pride and Prejudice', 'Jane Austen', 'Classic Fiction', 4);

-- Three members; IDs 1 to 3 are assigned automatically.
INSERT INTO Members (Name, Email, Phone) VALUES
    ('Amina Otieno', 'amina.otieno@example.com', '+254700111222'),
    ('Brian Mwangi', 'brian.mwangi@example.com', '+254711333444'),
    ('Chloe Wanjiru', 'chloe.wanjiru@example.com', '+254722555666');

-- Three loans; NULL ReturnDate means the book is still out.
INSERT INTO Loans (MemberID, ISBN, LoanDate, ReturnDate) VALUES
    (1, '9780135928615', '2026-11-20', '2026-11-30'),
    (1, '9780262046305', '2026-12-01', NULL),
    (2, '9780439708180', '2026-12-02', NULL);

-- Display every record in the three tables.
SELECT * FROM Books;
SELECT * FROM Members;
SELECT * FROM Loans;

-- 3. Retrieve all books borrowed by one member
-- JOINs add book and member details to each loan; WHERE picks member 1.
SELECT m.Name, b.ISBN, b.Title, b.Author, b.Genre,
       l.LoanDate, l.ReturnDate
FROM   Loans   AS l
JOIN   Books   AS b ON b.ISBN     = l.ISBN
JOIN   Members AS m ON m.MemberID = l.MemberID
WHERE  m.MemberID = 1
ORDER  BY l.LoanDate;

-- 4. Update the quantity of one book
-- Two new copies arrive; filtering on the primary key changes one row.
UPDATE Books
SET    Quantity = Quantity + 2
WHERE  ISBN = '9780262046305';

SELECT * FROM Books;

-- 5. Delete a member record
-- Brian (ID 2) has an open loan, so the foreign key blocks this delete.
DELETE FROM Members WHERE MemberID = 2;

-- Chloe (ID 3) has no loans, so her record is removed.
DELETE FROM Members WHERE MemberID = 3;

-- Final state of all three tables.
SELECT * FROM Books;
SELECT * FROM Members;
SELECT * FROM Loans;
