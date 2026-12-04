# CS 2203 Unit 4: Peer Responses

Author: Nicanor Maswili
Course: CS 2203 Databases 1

Post at least **2** replies by Wednesday, December 9 (minimum 75 words, three to four sentences or more). Each reply connects to the classmate's post, answers their question, adds a point tested on MariaDB or taken from documentation, cites a source with a link, and asks a question. Three drafts are provided; pick any two.

---

## Peer Response 1: to Salah Aldin Syala

Hi Salah,

Your reasoning for DECIMAL over floating-point grades is spot on, and your question about inappropriate types is a good one. I think the effects show up in all three areas you named. For integrity, storing dates as VARCHAR lets impossible values such as "2026-02-31" in and sorts "10" before "9", because text is compared character by character. For performance, joining an INT column to a VARCHAR column forces a conversion on every row and can stop the index from being used. For storage, CHAR(100) for names pads every short name to the full length. Age is a subtle case: INT is the right type, but an age goes stale on every birthday, so I would store a DATE of birth and calculate age with TIMESTAMPDIFF(YEAR, DateOfBirth, CURDATE()) when needed (MariaDB, n.d.). Would you filter on CourseName, as in your query, or on a unique course code that cannot be misspelled?

References

MariaDB. (n.d.). *TIMESTAMPDIFF*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-functions/date-time-functions/timestampdiff

---

## Peer Response 2: to Cheto Kevin

Hi Cheto,

I liked that you went beyond the query and explained how CREATE TABLE, INSERT, UPDATE, and DELETE fit into daily record keeping. On your question, I think keys and constraints do most of the work of preventing duplication. In the Enrollments table, a composite primary key on (StudentID, CourseID) makes it impossible to enroll the same student in CS101 twice, and foreign keys stop an enrollment from pointing to a course that does not exist. A UNIQUE constraint on student email and a CHECK keeping grades between 0 and 100 catch errors at the moment of entry. MariaDB evaluates every CHECK constraint before a row is inserted or updated, so a bad value never reaches the table (MariaDB, n.d.). One addition to the query: a Status column with WHERE Status = 'Enrolled' would leave out students who dropped the course. How would your design record a student who retakes the same course in a later term?

References

MariaDB. (n.d.). *CONSTRAINT*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/constraint

---

## Peer Response 3: to Moriba Doumbia

Hi Moriba,

Your point that the name limit should allow for long, multi-part names is important for an international university like ours. To answer your question, I would add NOT NULL on required fields, UNIQUE on email, a DATE of birth instead of a stored age so it never goes out of date, and foreign keys on every enrollment. Your CHECK idea is a good one, and I tested something similar on MariaDB: a CHECK keeping grades between 0 and 100 rejected a score of 105. One caution is that constraints can be switched off. MariaDB lets an administrator set check_constraint_checks to OFF, for example while bulk-loading old records, and rows loaded during that time are never checked (MariaDB, n.d.). After such a load, a query should look for values that break the rules. I also think your range of 0 to 130 could be tightened for a university, such as 15 to 100. Would you allow anyone to turn constraint checks off on a live student database, or only during planned data migrations?

References

MariaDB. (n.d.). *CONSTRAINT*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/constraint
