# Choosing SQL Data Types and Querying Enrolled Students

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 9, 2026

## Data Types for Names, Ages, and Grades

SQL domain types decide what a column can hold, how much space it uses, and which mistakes the DBMS rejects automatically (Vidhya et al., 2016, pp. 85-86; CBT Nuggets, 2019). For a university, I would choose them as follows.

**Names: VARCHAR(50) for FirstName and LastName, with a UTF-8 character set.** Names vary in length, and VARCHAR is a variable-length type (MariaDB, n.d.-c), so it stores only the characters actually used, while CHAR always reserves its full fixed length. Splitting first and last names allows sorting by surname. A university has international students, so the table should use utf8mb4, which stores names such as "José Muñoz" correctly. I tested this, and the accented letters were saved and returned without change.

**Ages: store DateOfBirth as DATE, not age.** An age column becomes wrong on every birthday unless someone updates it, while a birth date never changes. The query can calculate age when it is needed with TIMESTAMPDIFF(YEAR, DateOfBirth, CURDATE()) (MariaDB, n.d.-b). If a fixed age had to be stored, TINYINT UNSIGNED would be enough, because it holds 0 to 255 in one byte.

**Grades: DECIMAL(5,2) for numeric scores and CHAR(2) for letter grades.** DECIMAL stores exact values, so 87.50 stays 87.50, while FLOAT is approximate and can introduce rounding errors in GPA calculations (MariaDB, n.d.-a). A CHECK constraint keeps scores between 0 and 100; in my test, inserting 105 was rejected. Letter grades such as "A" or "B+" never exceed two characters, so CHAR(2) fits exactly.

Grades belong to an enrollment, not to a student, so they sit in a linking table:

```
CREATE TABLE Students (
    StudentID   INT AUTO_INCREMENT PRIMARY KEY,
    FirstName   VARCHAR(50) NOT NULL,
    LastName    VARCHAR(50) NOT NULL,
    DateOfBirth DATE        NOT NULL
);
CREATE TABLE Courses (
    CourseID   INT AUTO_INCREMENT PRIMARY KEY,
    CourseCode VARCHAR(10)  NOT NULL UNIQUE,
    CourseName VARCHAR(100) NOT NULL
);
CREATE TABLE Enrollments (
    StudentID    INT NOT NULL,
    CourseID     INT NOT NULL,
    Status       VARCHAR(10) NOT NULL DEFAULT 'Enrolled',
    NumericGrade DECIMAL(5,2) CHECK (NumericGrade BETWEEN 0 AND 100),
    LetterGrade  CHAR(2),
    PRIMARY KEY (StudentID, CourseID),
    FOREIGN KEY (StudentID) REFERENCES Students (StudentID),
    FOREIGN KEY (CourseID)  REFERENCES Courses (CourseID)
);
```

## Query for Students Enrolled in Computer Science 101

```
SELECT s.FirstName, s.LastName,
       TIMESTAMPDIFF(YEAR, s.DateOfBirth, CURDATE()) AS Age
FROM   Students AS s
JOIN   Enrollments AS e ON e.StudentID = s.StudentID
JOIN   Courses     AS c ON c.CourseID  = e.CourseID
WHERE  c.CourseCode = 'CS101'
  AND  e.Status = 'Enrolled'
ORDER  BY s.LastName, s.FirstName;
```

Each component has a clear job (Vidhya et al., 2016, pp. 90-96; Peterson, 2023):

- **SELECT** lists only the columns needed, and the alias Age names the calculated column.
- **FROM ... JOIN ... ON** connects the tables. Students and Courses have a many-to-many relationship, so Enrollments acts as the bridge, and each ON condition matches a foreign key to its primary key.
- **WHERE** keeps only rows for CS101 whose status is still "Enrolled", so students who dropped the course are left out. Filtering on the unique CourseCode avoids mistakes from similar course names.
- **ORDER BY** sorts the list by surname, so it is ready to use as a class roster.

I ran this on MariaDB with three sample students. One had dropped CS101, and the query correctly returned only the two who were still enrolled, with their current ages. In a real application, 'CS101' would be passed as a parameter in a prepared statement rather than typed into the SQL string, which protects against SQL injection.

## Question for Discussion

If a university stores both a numeric score and a letter grade, how would you keep the two consistent: a CHECK constraint, a grade-scale lookup table, or calculating the letter in each query? Which SQL category, DDL or DML, would each approach rely on?

## References

CBT Nuggets. (2019, July 14). *What is the SQL language?* [Video]. YouTube. https://www.youtube.com/watch?v=Bn-nTzkhEpQ

MariaDB. (n.d.-a). *DECIMAL*. MariaDB documentation. https://mariadb.com/docs/server/reference/data-types/numeric-data-types/decimal

MariaDB. (n.d.-b). *TIMESTAMPDIFF*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-functions/date-time-functions/timestampdiff

MariaDB. (n.d.-c). *VARCHAR*. MariaDB documentation. https://mariadb.com/docs/server/reference/data-types/string-data-types/varchar

Peterson, R. (2023, December 16). *SQL cheat sheet with commands & description (2024)*. Guru99. https://www.guru99.com/sql-cheat-sheet.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.
