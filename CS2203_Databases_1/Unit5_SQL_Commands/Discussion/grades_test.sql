-- Tests behind the Unit 5 discussion post (MariaDB 10.11)
DROP DATABASE IF EXISTS uni_db;
CREATE DATABASE uni_db;
USE uni_db;

CREATE TABLE Students (
    StudentID   INT AUTO_INCREMENT PRIMARY KEY,
    StudentName VARCHAR(100) NOT NULL
);
CREATE TABLE Courses (
    CourseID   VARCHAR(10) PRIMARY KEY,
    CourseName VARCHAR(100) NOT NULL
);
CREATE TABLE Grades (
    StudentID INT NOT NULL,
    CourseID  VARCHAR(10) NOT NULL,
    Semester  CHAR(7) NOT NULL,
    Grade     DECIMAL(5,2) CHECK (Grade BETWEEN 0 AND 100),
    PRIMARY KEY (StudentID, CourseID, Semester),
    FOREIGN KEY (StudentID) REFERENCES Students (StudentID),
    FOREIGN KEY (CourseID) REFERENCES Courses (CourseID) ON DELETE CASCADE
);
INSERT INTO Students (StudentName) VALUES ('Amina'), ('Brian'), ('Chloe');
INSERT INTO Courses VALUES ('CS1101', 'Programming Fundamentals'), ('CS1102', 'Legacy Pascal');
INSERT INTO Grades VALUES
    (1, 'CS1101', '2025-T1', 88.50), (2, 'CS1101', '2025-T1', 72.00),
    (1, 'CS1102', '2024-T3', 91.00), (3, 'CS1102', '2024-T3', 65.00);

-- Test 1: add a NOT NULL column with no DEFAULT to a table that has rows
ALTER TABLE Grades ADD COLUMN Credits TINYINT NOT NULL;
SELECT StudentID, CourseID, Credits FROM Grades;

-- Test 2: an UPDATE without WHERE changes every row; a transaction can undo it
START TRANSACTION;
UPDATE Grades SET Grade = 75.00;
SELECT StudentID, CourseID, Grade FROM Grades;
ROLLBACK;
SELECT StudentID, CourseID, Grade FROM Grades;

-- Test 3: a targeted correction
UPDATE Grades SET Grade = 78.00
WHERE StudentID = 2 AND CourseID = 'CS1101' AND Semester = '2025-T1';

-- Test 4: deleting a discontinued course cascades to its grades
SELECT COUNT(*) AS GradesBefore FROM Grades;
DELETE FROM Courses WHERE CourseID = 'CS1102';
SELECT COUNT(*) AS GradesAfter FROM Grades;
SELECT StudentID, AVG(Grade) AS Average FROM Grades GROUP BY StudentID;

-- Test 5: a bulk change, such as a 5-point curve for one course, capped at 100
UPDATE Grades SET Grade = LEAST(Grade + 5, 100)
WHERE CourseID = 'CS1101' AND Semester = '2025-T1';
SELECT StudentID, CourseID, Grade FROM Grades;
