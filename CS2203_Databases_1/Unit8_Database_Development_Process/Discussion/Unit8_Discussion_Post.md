Subject: The Waterfall Database Life Cycle, Safe Schema Changes, and Why Maintenance Never Stops

## The Waterfall stages in the database life cycle

Watt (n.d.) describes the waterfall model as "a strict sequence of steps where the output of one step is the input to the next." My running example is the marketplace database I built for Unit 7 (users, products, orders and order items).

**Requirement analysis.** Designers interview the people who will use the database and document its data and functional requirements, including an agreed meaning for each data element (Watt, n.d.). For the marketplace, this meant deciding whether one order can contain several products. The output describes what the data is, not how it is processed.

**Design.** Analysis turns the requirements into a conceptual model, usually an ER diagram, and logical design turns that into tables and constraints (Watt, n.d.). Watt warns that copying the ER diagram straight into SQL does not guarantee completeness, integrity, flexibility, efficiency and usability, so the design is refined. Here I decided that stock is a column on products and that orders reference users through a foreign key.

**Implementation.** The logical schema is realized as SQL tables and constraints. Watt (n.d.) recommends writing the DDL into a script file so there is "an independent record" of how the database was defined, and my Unit 7 demo kept its DDL in code so the schema was rebuilt identically on every run. The empty tables are then populated, either by importing existing data with the DBMS import tools or through the applications built for the database (Watt, n.d.).

**Testing.** Testing compares the built system with the design and requirements and produces an acceptance report or a list of errors (Watt, n.d.). For databases this covers integrity, security, performance and recoverability, for example checking that primary and foreign key rules reject bad rows (Database Systems Development Life Cycle, n.d.). In Unit 7, I confirmed that a sold-out product rolled back the whole order.

**Deployment.** Implementation may be staged, with an initial system validated before the final one is released (Watt, n.d.), and in the operation phase the database becomes fully functional for its users (Database Systems Development Life Cycle, n.d.). A known weakness is that integration with existing systems happens "in one go," and feedback from testers and customers is partly missing (WADIC, n.d.).

**Maintenance.** Maintenance handles changing requirements, bug fixes and moves to new environments, so the life cycle is "repeatedly revisited" (Watt, n.d.). So waterfall suits projects with clear, stable requirements (WADIC, n.d.).

## Altering a database safely

Bytebase organizes schema changes into four phases: plan, review, approve and deploy (Tianzhou, 2023). I would follow these steps:

1. **Plan.** Write each change as a numbered migration file in version control, so every environment receives the same script. A hand-edited fix between environments leaves two different schemas.
2. **Review.** Check how many rows the table holds. A small-looking ALTER on a 200-million-row table can hold an exclusive lock for a long time, so large changes should use online tools such as gh-ost or pt-osc that keep the table writable (Tianzhou, 2023).
3. **Protect data.** Take a backup first and avoid irreversible steps. A DROP COLUMN has no undo, and renaming a column can break application code that still uses the old name (Tianzhou, 2023). Adding a new column, copying the data, switching the code and dropping the old column later is safer.
4. **Deploy and verify.** Apply the change to test and staging before production, off-peak, and confirm row counts afterwards.

Database-level changes need equal care: MySQL's ALTER DATABASE changes overall characteristics stored in the data dictionary and requires the ALTER privilege (MySQL, n.d.). Snowflake's version can rename a database or change its Time Travel retention period (Snowflake, n.d.), which sets how far back dropped data can be recovered.

## Why maintenance is crucial

**Performance.** Index reviews and removing redundant data keep queries fast, while a slow database raises operating costs (Odogwu, 2022).

**Security.** Updates and patches carry fixes for stability and security, and outdated software exposes the database to known risks (Collins, 2023). Access permissions must also change as users join and leave (Database Systems Development Life Cycle, n.d.).

**Reliability.** Regular consistency checks catch corruption early, and systematic backups allow quick recovery after hardware failure (Collins, 2023). A backup counts only once a restore is tested.

## Question for discussion

Waterfall assumes requirements are fixed, yet maintenance keeps bringing schema changes. Would you treat each migration as a small waterfall of its own, or does a database that changes often need a more iterative model?

## References

Collins, E. (2023, October 12). *Ensuring optimal performance: A guide to routine database maintenance*. The 9th Door. https://the9thdoor.com/guide-to-routine-database-maintenance/

*Database systems development life cycle*. (n.d.). LibreTexts. https://eng.libretexts.org/Courses/Delta_College/Introduction_to_Database_Systems/01%3A_Introduction_to_Database_Systems_and_SQL/1.09%3A_Database_Systems_Development_Life_Cycle

MySQL. (n.d.). *15.1.2 ALTER DATABASE statement*. In *MySQL 8.3 reference manual*. https://dev.mysql.com/doc/refman/8.3/en/alter-database.html

Odogwu, C. (2022, February 26). *What is database maintenance and why is it important?* MUO. https://www.makeuseof.com/what-is-database-maintenance/

Snowflake. (n.d.). *ALTER DATABASE*. Snowflake Documentation. https://docs.snowflake.com/en/sql-reference/sql/alter-database

Tianzhou. (2023, May 19). *How to handle database migration / schema change?* Bytebase. https://www.bytebase.com/blog/how-to-handle-database-schema-change/

WADIC. (n.d.). *Advantages and disadvantages of the Waterfall Model*. https://wadic.net/waterfall-model-advantages-disadvantages/

Watt, A. (n.d.). *Database development process*. LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_(Watt)/01%3A_Chapters/1.13%3A_Chapter_13_Database_Development_Process
