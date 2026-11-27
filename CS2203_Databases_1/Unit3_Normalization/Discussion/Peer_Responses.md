# CS 2203 Unit 3: Peer Responses

Author: Nicanor Maswili
Course: CS 2203 Databases 1

Post at least **2** replies by Wednesday, December 2 (minimum 75 words, three to four sentences or more). Each reply connects to the classmate's post, answers their question with functional dependency reasoning, cites a course reading with a link, and asks a question. Three drafts are provided; pick any two.

---

## Peer Response 1: to Cheto Kevin

Hi Cheto,

Your BookAuthors table matches the design I proposed, and your point that the old structure misrepresents each author's contribution leads straight to your question. I think sales and royalties suffer most. If only one AuthorID is stored, a "sales by author" report credits the whole book to one person, so the co-author's totals are too low and any royalty split built on that report is wrong. Author records also drift: if staff work around the limit by entering the book twice, Peterson (2023) notes that the same fact stored in several rows leads to update anomalies, so a genre correction on one copy of the record leaves the other out of date. The bookstore would also struggle to answer simple questions such as "list every book this author has worked on." Would you add a royalty share column to BookAuthors to fix the payment problem?

References

Peterson, R. (2023, December 26). *What is normalization in DBMS (SQL)? 1NF, 2NF, 3NF example*. Guru99. https://www.guru99.com/database-normalization.html

---

## Peer Response 2: to Lord Michael Yinn Yinn

Hi Lord Michael,

Your summary table comparing the original and normalized schemas is very clear, especially the row showing how the partial dependency disappears. On your question, I think the answer depends on what each new attribute depends on. Authorship order and a royalty percentage for one specific book depend on the whole pair, (BookID, AuthorID) → AuthorOrder, RoyaltyShare, so they belong in BookAuthors and the table stays in 3NF. But if an author has one standard royalty rate across all books, that rate depends on AuthorID alone, which is a partial dependency, so it belongs in Authors instead (Watt & Eng, 2014, Chapter 12). One catch is that a simple column check cannot ensure that the shares for one book add up to 100 percent; that rule needs a trigger or application logic. For denormalization, I would accept it for read-heavy catalogue pages or reporting copies, never for the live tables. Have you seen a trigger used to enforce a rule like that?

References

Watt, A., & Eng, N. (2014). *Database design* (2nd ed.). BCcampus. https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/

---

## Peer Response 3: to Moriba Doumbia

Hi Moriba,

I liked how you explained that changing the key to (BookID, AuthorID) creates a partial dependency, because it shows why a junction table is needed rather than just a bigger key. On your question, the role belongs in BookAuthors, because it describes the link between one person and one book, not the person or the book alone. The key depends on the business rule. If each person has only one role per book, (BookID, AuthorID) → Role holds, so the pair stays the key and Role is an ordinary attribute. If one person can be both coauthor and editor of the same book, the pair no longer determines a single role, so Role must join the key: (BookID, AuthorID, Role). Watt and Eng (2014, Chapter 11) describe a determinant as the attribute set that fixes another value, which is exactly the test here. Would you store the roles as free text, or in a small Roles lookup table to keep the values consistent?

References

Watt, A., & Eng, N. (2014). *Database design* (2nd ed.). BCcampus. https://opentextbc.ca/dbdesign01/chapter/chapter-11-functional-dependencies/
