# CS 2203 Unit 5: Peer Responses

Author: Nicanor Maswili
Course: CS 2203 Databases 1

Post at least **2** replies by Wednesday, December 16 (minimum 75 words, three to four sentences or more). Each reply connects to the classmate's post, answers their question, adds a point tested on MariaDB or taken from documentation, cites a source with a link, and asks a question. Three drafts are provided; pick any two.

---

## Peer Response 1: to Elias Odike

Hi Elias,

Your point that recording semester alongside course lets an institution track retakes without overwriting earlier records is an important one. To answer your question, I think a status flag combined with ON DELETE RESTRICT works best. I tested the alternative on MariaDB: with ON DELETE CASCADE, deleting one discontinued course reported "1 row affected", yet it silently removed two grades as well. RESTRICT blocks that delete while grades still reference the course (MariaDB, n.d.-a). To keep the active schema clean, I added a Status column to Courses and created a view, `CREATE VIEW ActiveCourses AS SELECT CourseID, CourseName FROM Courses WHERE Status = 'Active';`. Everyday queries use the view, while the full history stays in the base tables (MariaDB, n.d.-b). One small note on your UPDATE example: storing 'B+' as text works for display, but a numeric grade is easier to average. Would you store both a numeric score and a letter grade, or calculate the letter when it is needed?

References

MariaDB. (n.d.-a). *Foreign keys*. MariaDB documentation. https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/optimization-and-indexes/foreign-keys

MariaDB. (n.d.-b). *CREATE VIEW*. MariaDB documentation. https://mariadb.com/docs/server/server-usage/views/create-view

---

## Peer Response 2: to Bashir Byson

Hi Bashir,

I liked that you confirmed your ALTER TABLE change with DESCRIBE, because verifying a structural change is easy to skip. To answer your question, I think institutions should retain the records and mark the course as discontinued, as you recommended. Transcripts, accreditation reviews, and long-term research all depend on those grades. I tested your lecturer_name example on MariaDB: adding a nullable column filled every existing row with NULL, which is honest, since the lecturer is simply unknown. The opposite case is riskier. When I added a NOT NULL column without a default, MariaDB silently filled every row with 0 and gave no warning (MariaDB, n.d.). One design question is whether lecturer_name belongs in grades at all. The same lecturer teaches every student in a class, so the name would repeat in every grade row, and a separate course offering table would avoid that. Where would you store the lecturer if one course had different lecturers in different semesters?

References

MariaDB. (n.d.). *ALTER TABLE*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/alter/alter-table

---

## Peer Response 3: to Moriba Doumbia

Hi Moriba,

Your suggestion to use a course code linked to a Courses table, so that "Intro to Biology" and "Introduction to Biology" cannot both appear, is a strong practical point. You also wrote that adding a required column without a default may fail depending on the system. I tested this on MariaDB 10.11, and it did not fail: every existing row silently received 0. That makes your advice to plan how existing rows are filled even more important. To answer your question, I would keep grades for as long as transcripts and accreditation require, but limit who can see personal details. A view containing only course, semester, and grade can support analysis, and staff who run reports can be granted access to that view instead of the full table (MariaDB, n.d.). After the retention period, names could be removed while anonymous grades stay for historical trends. Do you think anonymized grades would still be enough for accreditation reviews, or do reviewers need records linked to real students?

References

MariaDB. (n.d.). *GRANT*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/account-management-sql-statements/grant
