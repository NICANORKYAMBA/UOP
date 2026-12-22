# CS 2203 Unit 6: Peer Responses

Post at least **2** replies by Wednesday, December 23. Each reply was tested on MariaDB 10.11 using the u6_school test data in u6_tests.sql (a retake, a dropped enrollment, and two students named Brian Kamau). Three drafts are below.

---

## Peer Response 1: to Diana Casanova

Hi Diana,

I like that you grouped by StudentID as well as StudentName, because that keeps two students with the same name apart. I ran your query on my MariaDB test data, and it returned five students instead of the correct three. The extra two come from data your COUNT(e.CourseID) treats as separate courses. Brian (id 2) took course 10 twice, once dropped in term 1 and again in term 2, so he was counted as having two courses. Chloe has one active course and one dropped course. Changing to COUNT(DISTINCT e.CourseID) and adding WHERE e.status <> 'dropped' brought the result down to three. To answer your question, yes: my nested version that counted active enrollments in a subquery was harder to read, so I rewrote it with a JOIN and GROUP BY, and it returned the same three students. One small point on FULL JOIN: MariaDB and MySQL do not support it. When I tried, MariaDB gave error 1064, so I had to combine a LEFT JOIN and a RIGHT JOIN with UNION (MariaDB, n.d.). Do you think a status column belongs in the Enrollments table, or should dropped courses be deleted?

References

MariaDB. (n.d.). *JOIN syntax*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/joins/join-syntax

---

## Peer Response 2: to Abraham Kalenga

Hi Abraham,

Your point that Courses does not need to be joined is sharp, and your COUNT(DISTINCT e.course_id) handles repeated rows well. One thing I would test is the composite key (student_id, course_id). It blocks duplicates, but it would also block a legitimate retake, such as a student who drops a course one term and takes it again the next. In my test data I made the key (student_id, course_id, term), which accepts the retake but still rejects a true duplicate with error 1062. On your materialized view question, the answer depends on the database. MariaDB has no materialized views: CREATE MATERIALIZED VIEW failed with error 1064 on my server, so there you would build a summary table and refresh it with a scheduled job. In PostgreSQL, I would choose one for heavy reports that can tolerate slightly old data. REFRESH MATERIALIZED VIEW CONCURRENTLY avoids blocking readers but requires a unique index (PostgreSQL Global Development Group, n.d.). I would set the refresh rate by how stale the report can be, for example nightly for term statistics. Would you refresh on a timer or after each enrollment change?

References

PostgreSQL Global Development Group. (n.d.). *REFRESH MATERIALIZED VIEW*. PostgreSQL documentation. https://www.postgresql.org/docs/current/sql-refreshmaterializedview.html

---

## Peer Response 3: to Bashir Byson

Hi Bashir,

Your use of COUNT(DISTINCT e.CourseID) is a good choice, and showing TotalCourses in the output makes the result easy to check. When I ran the same logic on my MariaDB test data, it still included Chloe, who has one active and one dropped enrollment, so a status filter in the WHERE clause would make it exact. On your question, I would use a view for regular academic reports, because every report then shares one definition of an "enrolled student". However, MariaDB will not let you update through a view that uses GROUP BY; I got error 1288 when I tried. For heavy reports on thousands of rows, I would index the join columns or store totals in a summary table. Also note that MariaDB does not support FULL JOIN; it returned error 1064, so I combined LEFT and RIGHT joins with UNION instead (MariaDB, n.d.). Which factor would weigh most for you: speed, consistency, or security?

References

MariaDB. (n.d.). *JOIN syntax*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/joins/join-syntax
