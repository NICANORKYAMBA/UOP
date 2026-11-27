# Books With Many Authors: Keys and Functional Dependencies

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 2, 2026

## Why the Schema Struggles With Co-Authored Books

The problem starts with the primary key of Books. BookID is the key, so each BookID appears in exactly one row, and that row has room for only one AuthorID. A textbook like *Database Design* by Watt and Eng therefore cannot list both writers. Every workaround breaks something:

- **Add a second row with the same BookID.** The DBMS rejects it, because a primary key must be unique.
- **Give the same book a second BookID.** The title and genre are now stored twice, the store counts one book as two, and a title correction must be made in two places. This is the redundancy and update anomaly that Vidhya et al. (2016, p. 177) warn about.
- **Put "3, 7" in the AuthorID column.** This breaks first normal form, which allows only one value per cell, and the foreign key can no longer check that each author exists (Watt & Eng, 2014, Chapter 12).
- **Store only the first author.** The data becomes incomplete, and a search for the second author misses the book.

## The Functional Dependencies and Their Impact

A functional dependency X → Y means each value of X fixes exactly one value of Y (Vidhya et al., 2016, pp. 177-179). The schema contains these:

- **Authors:** AuthorID → AuthorName
- **Books:** BookID → Title, Genre, AuthorID
- **Derived through the foreign key:** BookID → AuthorName, because BookID fixes one AuthorID and AuthorID fixes one name.
- **Not dependencies:** AuthorName does not determine AuthorID, since two writers can share a name, and Title does not determine BookID, since different books can share a title. This is why the IDs, not names or titles, serve as keys.

The second line is the real issue. Because BookID is the key, the design claims BookID → AuthorID: one book, one author. That models the relationship as one-to-many, while in reality it is many-to-many. One book can have several authors, and one author can write several books. A book's authors are a multivalued fact, not a single value (Peterson, 2023). Through the derived dependency, every query that joins the two tables returns exactly one author name per book, so author searches, author pages, and royalty reports all miss co-authors.

Changing the key does not fix it. If we made the key of Books the composite (BookID, AuthorID) so that each author gets a row, Title and Genre would still depend on BookID alone. That is a partial dependency, so the table would fail second normal form, and the title would repeat once per author (Watt & Eng, 2014, Chapter 12). The dependency structure itself shows that author information does not belong inside Books.

## Proposed Changes to the Schema

The standard fix is a junction table that moves the relationship out of Books:

- **Authors** (AuthorID, AuthorName), unchanged
- **Books** (BookID, Title, Genre), with AuthorID removed
- **BookAuthors** (BookID, AuthorID, AuthorOrder), with the composite primary key (BookID, AuthorID); BookID references Books and AuthorID references Authors

A book with three writers now has one row in Books and three rows in BookAuthors, and the title is stored once. The dependencies become BookID → Title, Genre; AuthorID → AuthorName; and (BookID, AuthorID) → AuthorOrder. Every determinant is a key, which meets Boyce-Codd normal form (Watt & Eng, 2014, Chapter 12). AuthorOrder keeps the first, second, and third author in the right sequence for covers and citations.

Three further changes would make the design more robust:

1. **Referential actions.** Deleting a book should cascade to its BookAuthors rows, but deleting an author who still has books should be blocked.
2. **Genres.** If books can belong to several genres, the same pattern applies: a BookGenres table instead of a single Genre column.
3. **Unique ISBN.** An ISBN column with a unique constraint would stop the same edition from being entered twice under different BookIDs.

These steps follow the normalization approach described by CBT Nuggets (2021): find the facts that repeat, then give each fact its own table keyed by what determines it.

## Question for Discussion

A busy online catalogue may want to show "Watt and Eng" without joining three tables on every page view. When would you deliberately keep a denormalized author-list column in Books, and how would you keep it consistent with BookAuthors?

## References

CBT Nuggets. (2021, August 15). *How to normalize a database table* [Video]. YouTube. https://www.youtube.com/watch?v=siiYInWniFs

Peterson, R. (2023, December 9). *Functional dependency in DBMS: What is, types and examples*. Guru99. https://www.guru99.com/dbms-functional-dependency.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.

Watt, A., & Eng, N. (2014). *Database design* (2nd ed.). BCcampus. https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/
