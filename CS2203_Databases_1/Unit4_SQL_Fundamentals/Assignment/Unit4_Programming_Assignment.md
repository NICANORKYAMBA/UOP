# Building a Library Database With SQL

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 9, 2026

## Database Schema Overview

Books and Members each describe one entity, and Loans resolves their many-to-many relationship with two foreign keys plus dates. No detail is repeated, and every non-key column depends only on its own table's key (3NF).

Data types follow the SQL domain types in Vidhya et al. (2016, pp. 85-86): CHAR(13) for the fixed-length ISBN, VARCHAR for text of varying length, INT for counts and IDs, and DATE for loan dates. Primary keys, UNIQUE, NOT NULL, CHECK, and foreign keys protect integrity (MariaDB, n.d.-a, n.d.-b).

**Figure 1**

*Tables and Column Definitions*

[FIGURE figures/fig1_schema.png]

## Commented SQL Script

The script uses DDL (CREATE) to build the structure and DML (INSERT, SELECT, UPDATE, DELETE) to work with the data (Vidhya et al., 2016, pp. 86-96; Peterson, 2023).

[CODE library_system.sql]

## Query Results

**Figure 2**

*Inserting Records and Displaying All Three Tables*

[FIGURE figures/fig2_insert_select.png]

**Figure 3**

*All Books Borrowed by Member 1*

[FIGURE figures/fig3_member_loans.png]

Both of Amina's loans appear, including the unreturned one.

**Figure 4**

*Updating the Quantity of One Book*

[FIGURE figures/fig4_update.png]

**Figure 5**

*Deleting a Member and Final Table Contents*

[FIGURE figures/fig5_delete.png]

Brian's delete fails by design because he has an open loan; Chloe, with none, is removed (MariaDB, n.d.-a).

## References

MariaDB. (n.d.-a). *Foreign keys*. MariaDB documentation. https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/optimization-and-indexes/foreign-keys

MariaDB. (n.d.-b). *CONSTRAINT*. MariaDB documentation. https://mariadb.com/docs/server/reference/sql-statements/data-definition/constraint

Peterson, R. (2023, December 16). *SQL cheat sheet with commands & description (2024)*. Guru99. https://www.guru99.com/sql-cheat-sheet.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.
