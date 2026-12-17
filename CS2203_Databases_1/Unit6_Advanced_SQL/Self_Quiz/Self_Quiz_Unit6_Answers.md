# CS 2203 Unit 6: Self-Quiz Answers

1. **WHERE.** HAVING filters groups after GROUP BY; LIMIT only caps the number of rows.
2. **FULL JOIN.** It keeps unmatched rows from both tables and fills the gaps with NULL. (MariaDB has no FULL JOIN; emulate it with LEFT JOIN UNION RIGHT JOIN, tested in the Unit 6 discussion.)
3. **SELECT.**
4. **To combine rows from two or more tables based on related columns.**
5. **The first table specified in the query** (the left table).

## Review set (15 questions)

1. **ALTER TABLE products MODIFY COLUMN price NEW_TYPE.** MODIFY changes the type; CHANGE needs both the old and the new column name.
2. **SELECT.**
3. **By commas** (e.g. `SET a = 1, b = 2`).
4. **Alter** (`ALTER TABLE ... ADD COLUMN`).
5. **WHERE.**
6. **INSERT INTO table VALUES (val1, val2), (val3, val4), ...;**
7. **DISTINCT.**
8. **CREATE TABLE.**
9. **INSERT INTO employees VALUES (101, 'John Doe', 50000).**
10. **FALSE.** DROP COLUMN removes a column.
11. **Ranges of values.**
12. **GRANT.**
13. **Deletes the "employees" table if it exists and all its dependent objects.**
14. **Combine data from multiple tables.**
15. **The second table specified in the query** (the right table).
