# Managing Grade Records With DDL and DML

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 16, 2026

## Key Attributes for Grade Management

Each attribute answers one question about a grade:

- **student_id** identifies who earned the grade. A name cannot do this, because two students can share a name and names change.
- **student_name** makes reports readable, but it belongs in a Students table so a name change is made only once.
- **course** (stored as a course_id foreign key) identifies what the grade is for and links to course details such as credits.
- **grade** should be DECIMAL(5,2) with a CHECK between 0 and 100, so that scores are exact and impossible values are rejected.
- **semester** records when the grade was earned. Without it, a retaken course would leave two indistinguishable grades.

Together, (student_id, course_id, semester) forms a natural composite primary key, which prevents duplicate entries (Vidhya et al., 2016, pp. 86-87). These attributes also support analysis, such as average grades per course per semester, or pass rates over time.

## Adding a Column With ALTER TABLE

Suppose the registrar wants a credits column in Grades. My steps would be:

1. Back up the table and check how many rows it holds.
2. Run the change in a test copy first: `ALTER TABLE Grades ADD COLUMN Credits TINYINT NOT NULL DEFAULT 3;` (Peterson, 2023).
3. Fill correct values with UPDATE, since the default is only a placeholder.
4. Run `DESCRIBE Grades` and update any application code that reads the table.

The main challenge is what happens to existing rows. I tested this on MariaDB 10.11: adding a NOT NULL column with no default to a table with four grades succeeded, but every row silently received 0, with no warning. A 0 looks like real data and would distort GPA calculations. Another challenge is timing: ALTER TABLE waits for a metadata lock while any other connection is using the table (MariaDB, n.d.-a), so on a busy grading day it can stall.

## The Role of UPDATE

UPDATE changes values in existing rows, and its WHERE clause decides which rows (Vidhya et al., 2016, pp. 92-93; Yadav, 2022; MariaDB, n.d.-b). It is how errors are corrected, for example `UPDATE Grades SET Grade = 78 WHERE StudentID = 2 AND CourseID = 'CS1101' AND Semester = '2025-T1';`. Because the WHERE clause uses the full primary key, exactly one row changes. UPDATE also implements planned changes in bulk. In my test, `UPDATE Grades SET Grade = LEAST(Grade + 5, 100) WHERE CourseID = 'CS1101';` applied a five-point curve to that course only, capped at 100.

The danger is a missing or loose WHERE clause. In my test, `UPDATE Grades SET Grade = 75` changed all four grades at once. I had started a transaction first, so ROLLBACK restored the original values (MariaDB, n.d.-c). Dynamic environments add concurrency. When I held one grade inside an open transaction, a second session trying to update the same grade waited and then failed with a lock timeout instead of overwriting it. So I would keep transactions short, check the "rows affected" count before committing, and log who changed each grade and from what value.

## Removing Grades for Discontinued Courses

Deleting these grades would damage both integrity and history. Transcripts would lose courses students genuinely passed, GPAs would change, and the institution could no longer answer questions such as "How did pass rates change before the course was replaced?" Accreditation and legal rules also usually require grades to be kept.

The deletion can also be larger than it looks. In my test, with ON DELETE CASCADE, deleting one discontinued course reported "1 row affected", yet it silently removed two grades as well. Afterwards, one student disappeared from the average-grade report entirely, and another student's average changed.

A better approach is to keep the grades and mark the course instead: `ALTER TABLE Courses ADD COLUMN Status VARCHAR(12) NOT NULL DEFAULT 'Active';` and then `UPDATE Courses SET Status = 'Discontinued' WHERE CourseID = 'CS1102';`. Reports for current courses can filter on Status, while historical data stays complete. Foreign keys should use ON DELETE RESTRICT, so a course with grades cannot be deleted by accident.

## Question for Discussion

When a grade must be corrected, would you overwrite it with UPDATE and log the old value in an audit table, or insert a new grade row and keep both versions? Which approach better supports data integrity?

## References

MariaDB. (n.d.-a). *ALTER TABLE*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/alter/alter-table

MariaDB. (n.d.-b). *UPDATE*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/changing-deleting-data/update

MariaDB. (n.d.-c). *START TRANSACTION*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/transactions/start-transaction

Peterson, R. (2023, December 26). *MySQL - ALTER, DROP, RENAME, MODIFY*. Guru99. https://www.guru99.com/alter-drop-rename.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.

Yadav, A. (2022, February 28). *Create, insert, update, delete, select, truncate, drop statement in Oracle PL-SQL*. C# Corner. https://www.c-sharpcorner.com/article/create-insert-update-delete-select-truncate-drop-statement-in-oracle-pl-sq/
