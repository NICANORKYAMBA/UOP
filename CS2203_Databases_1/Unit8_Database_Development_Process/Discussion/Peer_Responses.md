# CS 2203 Unit 8: Peer Replies

## Reply to Ani Sargsyan

Hi Ani, your point about mapping every dependency before touching production is one I left out of my own post, and it is probably the step teams skip most often. On your question, I think it depends on what the change touches. Watt (n.d.) notes that "testing is usually the task that leads to the waterfall model iterating through the life cycle," so going back is expected, not a failure. If the change affects keys or constraints that protect integrity, such as a missing foreign key between orders and users, I would hold the release and retest, because fixing bad data after launch costs far more. If it is additive, such as a new optional column, I would go live and apply it as a versioned migration through the same review and staging steps Tianzhou (2023) describes. Where would you draw the line between a change that must block the release and one that can wait?

References

Tianzhou. (2023, May 19). *How to handle database migration / schema change?* Bytebase. https://www.bytebase.com/blog/how-to-handle-database-schema-change/

Watt, A. (n.d.). *Database development process*. LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_(Watt)/01%3A_Chapters/1.13%3A_Chapter_13_Database_Development_Process

## Reply to Cheto Kevin

Hi Cheto, the building analogy works well, and your mention of expand-and-contract is a practical way to change a schema without breaking running applications. To answer your question, I think the biggest risk of a strict waterfall with shifting requirements is that the team builds the wrong schema and only finds out in testing, when every change ripples through design and implementation. WADIC (n.d.) says waterfall suits projects whose requirements "are fixed, and clear," and admits that feedback from testers and customers during development is "partly missing." I would use a hybrid. Core entities such as customers and orders can be agreed up front, while the less certain parts are refined in short cycles. Watt (n.d.) already treats database design as iterative, with the first design "flexed" to improve it, so a hybrid fits the reading. Which parts of a schema do you think are safe to lock early, and which should stay open?

References

WADIC. (n.d.). *Advantages and disadvantages of the Waterfall Model*. https://wadic.net/waterfall-model-advantages-disadvantages/

Watt, A. (n.d.). *Database development process*. LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_(Watt)/01%3A_Chapters/1.13%3A_Chapter_13_Database_Development_Process

## Reply to Salah Aldin Syala

Hi Salah, your construction company example makes the steps concrete, especially verifying that a backup can be restored rather than just assuming it works. On your question, I think the balance comes from splitting one risky change into smaller safe ones. PostgreSQL shows how. Adding a constraint normally scans the whole table, but with NOT VALID that "potentially-lengthy scan is skipped" while new rows are still checked. A later VALIDATE CONSTRAINT checks the old rows and takes only a SHARE UPDATE EXCLUSIVE lock, so normal reads and writes can continue (PostgreSQL Global Development Group, n.d.). For your subcontractor payment status column, the team could add the column first, fill in existing rows in batches, and then enforce the rule. Each step is small, reversible and tested in staging, which protects both integrity and uptime. Would your team run these steps in one maintenance window or spread them over several days?

References

PostgreSQL Global Development Group. (n.d.). *ALTER TABLE*. PostgreSQL documentation. https://www.postgresql.org/docs/current/sql-altertable.html
