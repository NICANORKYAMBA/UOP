# CS 2203 Unit 3: Self-Quiz Answers

## Self-Quiz Unit 3 (5 questions)

| Q | Answer | Why |
|---|---|---|
| 1 | To accelerate data retrieval operations | Indexes let the DBMS find rows without scanning the whole table |
| 2 | An attribute whose value uniquely determines another attribute's value | In X → Y, X is the determinant (Watt & Eng, 2014, Chapter 11) |
| 3 | The dependence of one attribute on another | A functional dependency X → Y links attributes, not tables |
| 4 | inefficient use of storage and increased storage requirements | Duplicated data takes extra space and causes anomalies |
| 5 | Decrease redundancy | The main goal of normalization (Vidhya et al., 2016, pp. 184-190) |

## 15-question section

| Q | Answer | Why |
|---|---|---|
| 1 | A composite key is formed by combining multiple columns to uniquely identify a record, whereas a single-column primary key uses only one column | Definition of a composite key |
| 2 | Managing and maintaining the database system | Sharma et al. (2010, p. 227) describe the security administrator managing privileges and security policies inside the database. **Uncertain:** if marked wrong, the key is "Designing network architectures with a focus on security" (the Unit 1 key matched keywords the same way) |
| 3 | Views provide a virtual representation of data based on certain criteria | A view is a stored query, a virtual table |
| 4 | Entities of the same type participate in a relationship | For example, Employee supervises Employee |
| 5 | Requirements analysis | The conceptual model is built from the gathered requirements, before implementation |
| 6 | Data normalization | Organizing data to minimize redundancy |
| 7 | ACID guarantees the reliability and consistency of transactions | Atomicity, consistency, isolation, durability |
| 8 | Splitting the relation into smaller tables to remove redundancy | Removing repeating groups so every cell holds one value |
| 9 | Caching frequently accessed data | The buffer pool keeps data pages in memory |
| 10 | Database constraint | Primary key, foreign key, unique, and check constraints enforce integrity |
| 11 | Third Normal Form (3NF) | 3NF removes transitive dependencies (Watt & Eng, 2014, Chapter 12) |
| 12 | A subtype that has no common attributes with other subtypes | Disjoint subtypes do not overlap; an instance belongs to only one |
| 13 | It ensures that relationships between tables are maintained | Foreign keys must match existing primary keys |
| 14 | TRUE | NULL means missing or unknown |
| 15 | By analyzing and interpreting data to provide insights and recommendations | The data analyst's role |
