# Extending the Library Database With an Authors Table

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 16, 2026

This paper extends the Unit 4 library database, loads sample data, and runs the required queries on MariaDB 10.11. The complete tested script is in the Appendix.

## a. Extending the Schema

CREATE TABLE is a Data Definition Language (DDL) command that defines a new table, and ALTER TABLE changes the structure of an existing one (Vidhya et al., 2016, pp. 86-90). I created Authors with an auto-generated AuthorID as the primary key, a required Name, and a Nationality column. BirthYear uses SMALLINT with a CHECK constraint, so an impossible year such as 3026 is rejected.

A new table is only useful if it connects to the rest of the schema. I therefore used ALTER TABLE to add an AuthorID column to Books with a foreign key to Authors, so every book points to a real author (MariaDB, n.d.-a). I kept the Unit 4 Author text column, as the given schema requires. This choice also means book records keep their author names after Authors is dropped in part c.

**Figure 1**

*Creating Authors and Linking It to Books*

[FIGURE figures/fig1_authors_schema.png]

## b. Inserting Sample Data

INSERT is a Data Manipulation Language (DML) command that adds rows to a table (Vidhya et al., 2016, pp. 90-91; Yadav, 2022). I inserted 5 authors, 10 books (two per author), 20 members, and 8 loans, with each statement adding all rows for one table. Figures 2 to 4 show every INSERT being executed and MariaDB confirming the number of rows affected. The loans are needed for the borrowing query in part c, and Amina borrows Things Fall Apart twice to test duplicate handling. The count query in Figure 4 confirms the required totals, and Figures 5 and 6 list the stored rows.

**Figure 2**

*Inserting 5 Authors and 10 Books*

[FIGURE figures/fig2_insert_authors_books.png]

**Figure 3**

*Inserting 20 Members*

[FIGURE figures/fig3_insert_members.png]

**Figure 4**

*Inserting 8 Loans and Counting Rows in Each Table*

[FIGURE figures/fig4_insert_loans_counts.png]

**Figure 5**

*All Authors and Books*

[FIGURE figures/fig5_authors_books.png]

**Figure 6**

*All 20 Members*

[FIGURE figures/fig6_members.png]

## c. SQL Queries

### Books by a specific author

SELECT retrieves rows, and its WHERE clause keeps only those that meet a condition (Vidhya et al., 2016, pp. 93-95). The query joins Books to Authors on AuthorID and filters on the author's name. It returns both of Chinua Achebe's books. Filtering on Authors.Name rather than on the free-text Books.Author column avoids missed matches caused by spelling differences.

**Figure 7**

*Retrieving All Books by Chinua Achebe*

[FIGURE figures/fig7_books_by_author.png]

### Dropping the Authors table

DROP TABLE removes a table's structure and all of its data permanently (Peterson, 2023; Yadav, 2022). My first attempt failed with error 1451 because the foreign key in Books still referenced Authors. MariaDB refuses to drop a table that another table depends on, which protects referential integrity (MariaDB, n.d.-b). I removed the foreign key and the AuthorID column with ALTER TABLE, then dropped Authors successfully. SHOW TABLES confirms that only the three original tables remain.

**Figure 8**

*Dropping Authors After Removing the Foreign Key*

[FIGURE figures/fig8_drop_authors.png]

### Members who borrowed a specific book

This query joins Members, Loans, and Books and filters on the title Things Fall Apart. Because Amina borrowed it twice, SELECT DISTINCT is used so that each borrower is listed once, since DISTINCT removes duplicate rows from a result (MariaDB, n.d.-c). The result is three members: Amina, David, and Irene.

**Figure 9**

*Members Who Borrowed Things Fall Apart*

[FIGURE figures/fig9_members_borrowed.png]

### Adding MembershipType to Members

ALTER TABLE ... ADD COLUMN adds the new attribute without recreating the table (Peterson, 2023). Because Members already had 20 rows, I declared the column NOT NULL with DEFAULT 'Standard', so existing members received a valid value immediately (MariaDB, n.d.-a). A CHECK constraint limits the column to Standard, Student, or Premium, and UPDATE changes existing rows that match a WHERE condition (Vidhya et al., 2016, pp. 92-93). I chose VARCHAR with CHECK over the MySQL-specific ENUM type because it behaves the same way in other database systems. An UPDATE then moved three members to the Student type, and the grouped count confirms 17 Standard and 3 Student members.

**Figure 10**

*Altering Members and Assigning Membership Types*

[FIGURE figures/fig10_alter_members.png]

## References

MariaDB. (n.d.-a). *ALTER TABLE*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/alter/alter-table

MariaDB. (n.d.-b). *DROP TABLE*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/drop/drop-table

MariaDB. (n.d.-c). *SELECT*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/select

Peterson, R. (2023, December 26). *MySQL - ALTER, DROP, RENAME, MODIFY*. Guru99. https://www.guru99.com/alter-drop-rename.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.

Yadav, A. (2022, February 28). *Create, insert, update, delete, select, truncate, drop statement in Oracle PL-SQL*. C# Corner. https://www.c-sharpcorner.com/article/create-insert-update-delete-select-truncate-drop-statement-in-oracle-pl-sq/

## Appendix: Complete SQL Script

[CODE library_system_u5.sql]
