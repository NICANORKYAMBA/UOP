-- CS2203 Unit 6 discussion: test database (MariaDB 10.11)
DROP DATABASE IF EXISTS u6_school;
CREATE DATABASE u6_school;
USE u6_school;

CREATE TABLE Students (
  student_id INT PRIMARY KEY,
  first_name VARCHAR(50) NOT NULL,
  last_name  VARCHAR(50) NOT NULL,
  email      VARCHAR(100) NOT NULL UNIQUE
);
CREATE TABLE Courses (
  course_id INT PRIMARY KEY,
  code      VARCHAR(10) NOT NULL UNIQUE,
  title     VARCHAR(100) NOT NULL
);
CREATE TABLE Enrollments (
  student_id INT NOT NULL,
  course_id  INT NOT NULL,
  term       VARCHAR(10) NOT NULL,
  status     VARCHAR(10) NOT NULL DEFAULT 'active'
             CHECK (status IN ('active', 'completed', 'dropped')),
  PRIMARY KEY (student_id, course_id, term),
  FOREIGN KEY (student_id) REFERENCES Students(student_id),
  FOREIGN KEY (course_id)  REFERENCES Courses(course_id)
);

INSERT INTO Students VALUES
 (1,'Amina','Otieno','amina@uni.test'),
 (2,'Brian','Kamau','brian@uni.test'),
 (3,'Chloe','Wanjiru','chloe@uni.test'),
 (4,'David','Mwangi','david@uni.test'),
 (5,'Brian','Kamau','brian.k2@uni.test'),
 (6,'Esther','Njeri','esther@uni.test');
INSERT INTO Courses VALUES
 (10,'CS2203','Databases 1'),(11,'CS2204','Computer Networks'),
 (12,'MATH1280','Statistics'),(13,'PHIL1404','Global Ethics');
INSERT INTO Enrollments VALUES
 (1,10,'T2','active'),(1,11,'T2','active'),            -- Amina: 2 courses
 (2,10,'T1','dropped'),(2,10,'T2','active'),           -- Brian 2: same course twice
 (3,10,'T2','active'),(3,12,'T2','dropped'),           -- Chloe: 1 active + 1 dropped
 (4,10,'T2','active'),(4,11,'T2','active'),(4,12,'T2','completed'), -- David: 3
 (5,11,'T2','active'),(5,12,'T2','active');            -- second Brian Kamau: 2
-- Esther (6) has no enrollments; PHIL1404 (13) has no students.

-- T1. Main query: students in at least two different courses (dropped excluded)
SELECT s.student_id, s.first_name, s.last_name, COUNT(DISTINCT e.course_id) AS courses
FROM Students s
JOIN Enrollments e ON e.student_id = s.student_id
WHERE e.status <> 'dropped'
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(DISTINCT e.course_id) >= 2
ORDER BY s.student_id;

-- T2. Naive version: COUNT(*), no status filter, grouped by name
SELECT s.first_name, s.last_name, COUNT(*) AS rows_counted
FROM Students s JOIN Enrollments e ON e.student_id = s.student_id
GROUP BY s.first_name, s.last_name
HAVING COUNT(*) >= 2;

-- T3. Same result with a nested subquery
SELECT student_id, first_name, last_name FROM Students
WHERE student_id IN (SELECT student_id FROM Enrollments
                     WHERE status <> 'dropped'
                     GROUP BY student_id
                     HAVING COUNT(DISTINCT course_id) >= 2)
ORDER BY student_id;

-- T4. LEFT JOIN: students with no enrollments
SELECT s.first_name, s.last_name FROM Students s
LEFT JOIN Enrollments e ON e.student_id = s.student_id
WHERE e.student_id IS NULL;

-- T5. RIGHT JOIN: courses nobody has taken
SELECT c.code FROM Enrollments e
RIGHT JOIN Courses c ON c.course_id = e.course_id
WHERE e.course_id IS NULL;

-- T6. FULL JOIN is not supported in MariaDB
SELECT s.first_name, e.course_id FROM Students s FULL JOIN Enrollments e ON e.student_id = s.student_id;

-- T7. FULL JOIN emulated with LEFT JOIN UNION RIGHT JOIN
SELECT s.first_name, c.code FROM Students s
  LEFT JOIN Enrollments e ON e.student_id = s.student_id
  LEFT JOIN Courses c ON c.course_id = e.course_id
UNION
SELECT s.first_name, c.code FROM Students s
  JOIN Enrollments e ON e.student_id = s.student_id
  RIGHT JOIN Courses c ON c.course_id = e.course_id
ORDER BY first_name IS NULL, first_name, code;

-- T8. Integrity: entity (duplicate key) and referential (missing student)
INSERT INTO Enrollments VALUES (1,10,'T2','active');
INSERT INTO Enrollments VALUES (99,10,'T2','active');

-- T9. View limitation 1: an aggregated view is not updatable
CREATE VIEW course_load AS
  SELECT student_id, COUNT(DISTINCT course_id) AS courses
  FROM Enrollments WHERE status <> 'dropped' GROUP BY student_id;
UPDATE course_load SET courses = 5 WHERE student_id = 1;

-- T10. View limitation 2: inserts through a view can bypass its filter unless WITH CHECK OPTION
CREATE VIEW active_enrollments AS
  SELECT student_id, course_id, term, status FROM Enrollments WHERE status = 'active'
  WITH CHECK OPTION;
INSERT INTO active_enrollments VALUES (6,13,'T2','dropped');

-- T11. View limitation 3: changing a base table breaks dependent views
CREATE VIEW student_emails AS SELECT student_id, email FROM Students;
ALTER TABLE Students CHANGE email email_address VARCHAR(100) NOT NULL;
SELECT * FROM student_emails;
CHECK TABLE student_emails;

-- T12. UNION removes duplicates; UNION ALL keeps them (FULL JOIN emulation: 12 vs 24 rows)
SELECT COUNT(*) AS union_all_rows FROM (
SELECT s.first_name, c.code FROM Students s LEFT JOIN Enrollments e ON e.student_id = s.student_id LEFT JOIN Courses c ON c.course_id = e.course_id
UNION ALL
SELECT s.first_name, c.code FROM Students s JOIN Enrollments e ON e.student_id = s.student_id RIGHT JOIN Courses c ON c.course_id = e.course_id) x;
