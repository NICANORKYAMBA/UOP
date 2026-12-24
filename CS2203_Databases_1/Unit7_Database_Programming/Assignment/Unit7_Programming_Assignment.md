# Transactions, SQL Types, and Database Connectivity for an Online Marketplace

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 30, 2026

To support my answers with evidence, I built a small version of the marketplace in MariaDB 10.11 and tested it from a Java program through JDBC.

## Part 1: Transactions for Orders and Inventory

A transaction is a group of database operations that the system treats as a single logical unit of work (Vidhya et al., 2016, pp. 200–203). Atomicity means all operations in a transaction complete or none do, which prevents partial updates (Zanini, 2023). Consistency keeps rules such as "stock cannot be negative" true, isolation stops concurrent orders from interfering, and durability keeps committed orders after a crash (Vidhya et al., 2016, p. 206).

Placing an order touches several tables, so I run it as one transaction:

1. Turn off auto-commit, because the JDBC default commits every statement separately (Oracle, n.d.-b).
2. Insert the order row.
3. For each item, lock the product row with SELECT ... FOR UPDATE, check the stock, decrease it, and insert the order line.
4. Update the order total and commit. If any step fails, roll everything back.

**Table 1**

*Results of the Order Transactions in the Test Database*

| Test | Outcome | Stock afterwards |
|---|---|---|
| Amina buys 2 headphones and 1 charger | COMMIT, total $92.50 | Headphones 3, charger 0 |
| Brian buys 1 headphone and 1 charger (sold out) | ROLLBACK on the second item | Headphones still 3; no order rows left |
| Brian and Chloe try to buy the last basket at the same moment | One COMMIT, one ROLLBACK | Basket 0, not −1 |

The second test shows why atomicity matters. The headphone stock had already been reduced inside the transaction when the charger check failed, and the rollback restored it. The third test shows isolation: the row lock made the second buyer wait and then see zero stock, so one item was not sold twice. If the server crashed midway, the system log would let the database undo the unfinished order during recovery (Vidhya et al., 2016, pp. 205–206).

## Part 2: Static, Dynamic, and Embedded SQL

**Static SQL** has statement text that is fixed when the program is written; only the values change. The checkout statements above are static, and as precompiled PreparedStatements the database can run them without compiling them again (Oracle, n.d.-a), which suits the busiest operations.

**Dynamic SQL** is built while the program runs, when the full statement is not known in advance (Vidhya et al., 2016, pp. 166–167). Product search is the natural case, because shoppers pick different filters. My search added a condition only for the filters used, producing for example "WHERE 1=1 AND category = ? AND price <= ?". The values are bound to "?" parameter markers rather than pasted into the text (MariaDB, n.d.). This blocks SQL injection: a search for the name *x' OR '1'='1* returned zero rows instead of every product.

**Embedded SQL** places SQL statements directly inside a host language such as C. Host variables, declared in the host program and marked with a colon inside the SQL, carry values between the program and the database, and a precompiler converts the SQL before normal compilation (Vidhya et al., 2016, pp. 162–164). In the marketplace, it could suit a fixed nightly batch job, such as calculating seller payouts.

## Part 3: JDBC and ODBC

**JDBC** is the Java API for database access. The application calls DriverManager.getConnection() with a URL, and a vendor driver in the classpath handles communication, so the same code can work with any database that has a driver (Baeldung, 2024). My demo connected with the MariaDB Connector/J 3.4.1 driver using the URL "jdbc:mariadb://host:3306/u7_market". The Java order, catalog, and review services would take connections from a pool, use PreparedStatement for all queries, and manage transactions as in Part 1.

**ODBC** is a standard database interface that Microsoft introduced in 1992. Its architecture has three parts: the application, an ODBC driver manager, and a driver. The driver manager chooses the right driver, and the driver translates ODBC calls into commands the database understands (insightsoftware, 2023). In the marketplace, ODBC fits the tools that are not written in Java. Examples include business intelligence dashboards, seller spreadsheet reports, and Python analytics scripts. Each connects through a configured data source name, so the database can change without rewriting the reports.

JDBC therefore serves the Java application that runs the store, and ODBC serves the reporting tools around it.

## References

Baeldung. (2024, January 8). *Introduction to JDBC*. https://www.baeldung.com/java-jdbc

insightsoftware. (2023, June 10). *What is ODBC – Open database connectivity*. https://insightsoftware.com/blog/what-is-odbc/

MariaDB. (n.d.). *PREPARE statement*. MariaDB Documentation. https://mariadb.com/kb/en/prepare-statement/

Oracle. (n.d.-a). *Using prepared statements*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/jdbc/basics/prepared.html

Oracle. (n.d.-b). *Using transactions*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/jdbc/basics/transactions.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. (2016). *Database management systems*. Alpha Science International.

Zanini, A. (2023, February 14). *Database transactions 101: The essential guide*. DbVisualizer. https://www.dbvis.com/thetable/database-transactions-101-the-essential-guide/
