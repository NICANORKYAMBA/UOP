-- Test of the Unit 4 discussion schema and query (MariaDB 10.11)
DROP DATABASE IF EXISTS university_db;
CREATE DATABASE university_db CHARACTER SET utf8mb4;
USE university_db;
CREATE TABLE Students (
    StudentID   INT AUTO_INCREMENT PRIMARY KEY,
    FirstName   VARCHAR(50)  NOT NULL,
    LastName    VARCHAR(50)  NOT NULL,
    DateOfBirth DATE         NOT NULL
);
CREATE TABLE Courses (
    CourseID   INT AUTO_INCREMENT PRIMARY KEY,
    CourseCode VARCHAR(10)  NOT NULL UNIQUE,
    CourseName VARCHAR(100) NOT NULL
);
CREATE TABLE Enrollments (
    StudentID    INT NOT NULL REFERENCES Students(StudentID),
    CourseID     INT NOT NULL REFERENCES Courses(CourseID),
    Status       VARCHAR(10) NOT NULL DEFAULT 'Enrolled',
    NumericGrade DECIMAL(5,2) CHECK (NumericGrade BETWEEN 0 AND 100),
    LetterGrade  CHAR(2),
    PRIMARY KEY (StudentID, CourseID)
);
INSERT INTO Students (FirstName, LastName, DateOfBirth) VALUES
 ('Amina','Otieno','2003-05-14'), ('José','Muñoz','1998-11-02'), ('Wei','Zhang','2001-01-30');
INSERT INTO Courses (CourseCode, CourseName) VALUES ('CS101','Computer Science 101'), ('MA101','Calculus I');
INSERT INTO Enrollments VALUES (1,1,'Enrolled',87.50,'B+'), (2,1,'Enrolled',NULL,NULL), (3,1,'Dropped',NULL,NULL), (3,2,'Enrolled',91.00,'A');
SELECT s.FirstName, s.LastName,
       TIMESTAMPDIFF(YEAR, s.DateOfBirth, CURDATE()) AS Age
FROM   Students AS s
JOIN   Enrollments AS e ON e.StudentID = s.StudentID
JOIN   Courses     AS c ON c.CourseID  = e.CourseID
WHERE  c.CourseCode = 'CS101'
  AND  e.Status = 'Enrolled'
ORDER  BY s.LastName, s.FirstName;
INSERT INTO Enrollments VALUES (2,2,'Enrolled',105,'A');
