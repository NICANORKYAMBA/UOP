# Joins, Subqueries, and Views for Student Enrollment Data

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 23, 2026

## Students Enrolled in at Least Two Courses

I tested everything below in MariaDB 10.11. Enrollments has the primary key (student_id, course_id, term), and both IDs are foreign keys.

```
SELECT s.student_id, s.first_name, s.last_name
FROM Students s
JOIN Enrollments e ON e.student_id = s.student_id
WHERE e.status <> 'dropped'
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(DISTINCT e.course_id) >= 2;
```

Each part guards against a specific error:

- **The JOIN** keeps only students with enrollments.
- **WHERE** removes dropped courses before counting.
- **GROUP BY student_id**, not by name, keeps my two students called Brian Kamau apart.
- **COUNT(DISTINCT course_id)** counts a retaken course only once.
- **HAVING** filters the groups after counting, which WHERE cannot do.

The query returned three students. A naive version using COUNT(*) and grouping by name returned four: it wrongly included Chloe, who has one active and one dropped course, and merged the two Brians into one row with four enrollments. The data had integrity, meaning it was complete and consistent, but only the careful query gave a valid answer matching reality (Segner, 2023).

The constraints protect the data the query reads. Entity integrity requires a primary key with no null parts, and referential integrity requires every foreign key to match an existing primary key (Watt, n.d.). In my tests, a duplicate enrollment failed with error 1062, and an enrollment for a non-existent student failed with error 1452, so the join never counts orphan rows.

## Types of Joins

Joins combine rows from two tables through related columns (Vidhya et al., 2016, pp. 142–146).

- **INNER JOIN** returns only matching rows, such as students with their courses for a class list.
- **LEFT JOIN** returns every row from the left table, with NULLs where there is no match. Adding `WHERE e.student_id IS NULL` found Esther, who is not enrolled in anything, so the registrar could contact her.
- **RIGHT JOIN** keeps every row from the right table. Placing Courses on the right found PHIL1404, which has no students and may need to be cancelled.
- **FULL JOIN** keeps unmatched rows from both sides, which suits an audit report. MariaDB supports only LEFT and RIGHT outer joins (MariaDB, n.d.-a), so my FULL JOIN failed with error 1064, but LEFT JOIN UNION RIGHT JOIN produced the full result, including Esther and PHIL1404.

## The Value of Nested Selects, Subqueries, and Unions

A subquery is a query placed inside another query, most often in the WHERE clause to narrow the outer query's results (Chris, 2022). I rewrote my query as `WHERE student_id IN (SELECT student_id FROM Enrollments ... HAVING COUNT(DISTINCT course_id) >= 2)`, and it returned the same three students. Subqueries break a question into steps, finding the students first and then their names (Vidhya et al., 2016, pp. 116–117), and they can compare rows with an aggregate, such as students whose course load is above average. UNION combines the results of several SELECT statements and removes duplicate rows (Vidhya et al., 2016, pp. 103–104). This mattered in my FULL JOIN workaround: UNION returned 12 rows, while UNION ALL returned 24, because every matched pair appeared in both halves. Together, they let one statement answer questions that would otherwise need several queries and manual merging.

## Challenges With Views and Strategies

A view is a stored query that behaves like a virtual table (Vidhya et al., 2016, pp. 121–123). My tests showed three challenges.

1. **Not every view can be updated.** Updating my aggregated `course_load` view failed with error 1288 ("not updatable"). MariaDB does not allow updates through views that use GROUP BY, DISTINCT, UNION, or aggregate functions (MariaDB, n.d.-b). Strategy: treat summary views as read-only reports and write to the base tables.
2. **Writes can escape a view's filter.** Without a safeguard, a row inserted through an "active enrollments" view could be marked 'dropped'. Adding WITH CHECK OPTION made that insert fail with error 1369 (MariaDB, n.d.-b).
3. **Schema changes silently break views.** After I renamed the email column in Students, the `student_emails` view failed with error 1356, and CHECK TABLE reported it as "Corrupt". Strategy: keep view definitions in version control with the table migrations and run CHECK TABLE on every view in the deployment pipeline, a check that in my DevOps work catches breakage before users do.

**Question:** Since MariaDB has no FULL JOIN, would you rather emulate it with LEFT JOIN UNION RIGHT JOIN, or redesign the report so that a FULL JOIN is not needed?

## References

Chris, K. (2022, October 4). *SQL subquery – How to sub query in SELECT statement*. freeCodeCamp. https://www.freecodecamp.org/news/sql-subquery-how-to-sub-query-in-select-statement/

MariaDB. (n.d.-a). *JOIN syntax*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/joins/join-syntax

MariaDB. (n.d.-b). *Inserting and updating with views*. MariaDB documentation. https://mariadb.com/docs/server/server-usage/views/inserting-and-updating-with-views

Segner, M. (2023, March 24). *Data integrity vs. data validity: Key differences with a zoo analogy*. Monte Carlo Data. https://www.montecarlodata.com/blog-data-integrity-vs-data-validity/

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.

Watt, A. (n.d.). *Chapter 9: Integrity rules and constraints*. In *Database design*. LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_(Watt)/01%3A_Chapters/1.09%3A_Chapter_9_Integrity_Rules_and_Constraints
