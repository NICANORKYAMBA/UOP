# Normalizing a Library Books Relation

**Course:** CS 2203 Databases 1
**Student:** Nicanor Maswili
**Due:** December 2, 2026

## a) Normalization and Why It Matters

Normalization is the process of organizing attributes into relations, guided by functional dependencies and keys, so that each fact is stored only once (Vidhya et al., 2016, pp. 184-190; CBT Nuggets, 2021). A functional dependency X → Y means a value of X fixes exactly one value of Y; X is the determinant (Watt & Eng, 2014, Chapter 11).

It is essential because redundant data causes three anomalies (Vidhya et al., 2016, p. 177; Peterson, 2023b):

- **Update:** five copies store the publisher five times, so changing one row leaves the others wrong.
- **Insertion:** a new edition cannot be recorded until a copy exists.
- **Deletion:** removing the last copy also erases the title and price.

## Assumptions

Because the relation is unnormalized, I assume:

1. Author and Genre may hold lists, such as "Kurose; Ross".
2. Book_ID identifies one physical copy, and several copies can share an ISBN.
3. One ISBN is one edition with one title, publisher, year, and price.

## b) and c) Normalization Steps and Their Functional Dependencies

The original relation contains these dependencies:

- **FD1:** Book_ID → ISBN (each copy belongs to one edition)
- **FD2:** ISBN → Title, Publisher, Publication_Year, Price
- **FD3:** Book_ID → Title, Publisher, Publication_Year, Price (by transitivity)
- **Multivalued facts:** an edition has independent sets of authors and genres (Peterson, 2023a).

### 1NF: Atomic values

1NF requires a single value at every row and column intersection (Watt & Eng, 2014, Chapter 12), so each row holds one author and one genre:

Books_1NF (**Book_ID, Author, Genre**, ISBN, Title, Publisher, Publication_Year, Price)

The key becomes (Book_ID, Author, Genre), and a copy with two authors and two genres needs four rows repeating the title and price.

### 2NF: Remove partial dependencies

FD1 and FD3 depend on Book_ID alone, only part of the key, which 2NF forbids (Watt & Eng, 2014, Chapter 12). They move to a table keyed by Book_ID, and the independent author and genre lists get separate tables:

- Copy_Info (**Book_ID**, ISBN, Title, Publisher, Publication_Year, Price)
- Copy_Author (**Book_ID, Author**)
- Copy_Genre (**Book_ID, Genre**)

### 3NF: Remove transitive dependencies

In Copy_Info, the non-key attribute ISBN determines the edition details (FD2), so they repeat for every copy. 3NF forbids a non-key attribute determining another (Peterson, 2023b), so I split on ISBN. Authors and genres describe the edition, not the copy, so they are re-keyed on ISBN:

- Copy (**Book_ID**, ISBN → Edition)
- Edition (**ISBN**, Title, Publisher, Publication_Year, Price)
- Edition_Author (**ISBN, Author**)
- Edition_Genre (**ISBN, Genre**)

### BCNF: Every determinant must be a candidate key

A relation is in BCNF only if every determinant is a candidate key (Watt & Eng, 2014, Chapter 12):

**Table 1**

*BCNF Test of the 3NF Tables*

| Table | Determinants | Candidate key? |
|---|---|---|
| Copy | Book_ID | Yes |
| Edition | ISBN | Yes |
| Edition_Author | none (all-key table) | Yes |
| Edition_Genre | none (all-key table) | Yes |

BCNF differs from 3NF only when a table has more than one candidate key and some determinant is not a key (Vidhya et al., 2016, pp. 192-194; CodeLucky, 2025). No table here has that pattern, so the 3NF design is already in BCNF. Because two writers can share a name, I add Author (**Author_ID**, Author_Name); its only determinant is its key, so BCNF holds.

**Table 2**

*How Each Dependency Is Addressed*

| Dependency | Resolved in | Now stored in |
|---|---|---|
| Lists in Author and Genre | 1NF | One value per row |
| FD1 and FD3 (partial) | 2NF | Copy_Info, then Copy |
| Authors and genres (multivalued) | 2NF | Separate tables |
| FD2 (transitive) | 3NF | Edition |

**Figure 1**

*Final BCNF Schema*

[FIGURE figures/fig1_bcnf_schema.png]

Tested in SQLite, the schema stored a shared title once and rejected orphan copies.

## d) Higher Versus Lower Normal Forms

**Database design.** At 3NF and BCNF, each table describes one subject, so the schema is easier to understand and extend, at the cost of more tables and keys (Peterson, 2023b). 1NF and 2NF need fewer tables but mix subjects.

**Querying efficiency.** Normalized tables are smaller and an update touches one row, but listing a copy with its title and authors needs joins across four tables, which slow reads as data grows (Peterson, 2023b). A 1NF table needs no joins but stores far more data.

**Data integrity.** Higher forms win clearly: a publisher change is made once in Edition, and foreign keys block orphan copies. At 1NF, one fact sits in many rows that can drift apart.

In practice, I would keep the live system in BCNF and serve heavy reports from a denormalized view or read-only copy.

## References

CBT Nuggets. (2021, August 15). *How to normalize a database table* [Video]. YouTube. https://www.youtube.com/watch?v=siiYInWniFs

CodeLucky. (2025, May 19). *Database normalization: Boyce-Codd normal form (BCNF) explained for beginners* [Video]. YouTube. https://www.youtube.com/watch?v=W5-YsKL2ftA

Peterson, R. (2023a, December 9). *Functional dependency in DBMS: What is, types and examples*. Guru99. https://www.guru99.com/dbms-functional-dependency.html

Peterson, R. (2023b, December 26). *What is normalization in DBMS (SQL)? 1NF, 2NF, 3NF example*. Guru99. https://www.guru99.com/database-normalization.html

Vidhya, V., Jeyaram, G., & Ishwarya, K. R. (2016). *Database management systems*. Alpha Science International.

Watt, A., & Eng, N. (2014). *Database design* (2nd ed.). BCcampus. https://opentextbc.ca/dbdesign01/
