.read schema.sql
INSERT INTO Edition VALUES ('9780135928615','Computer Networking: A Top-Down Approach','Pearson',2021,120.00);
INSERT INTO Copy VALUES ('B001','9780135928615'),('B002','9780135928615');
INSERT INTO Author VALUES (1,'James Kurose'),(2,'Keith Ross');
INSERT INTO Edition_Author VALUES ('9780135928615',1),('9780135928615',2);
INSERT INTO Edition_Genre VALUES ('9780135928615','Computer Science'),('9780135928615','Textbook');
.headers on
SELECT 'Edition rows' AS item, COUNT(*) AS n FROM Edition UNION ALL SELECT 'Author links', COUNT(*) FROM Edition_Author;
SELECT c.Book_ID, e.Title, GROUP_CONCAT(a.Author_Name, '; ') AS Authors
FROM Copy c JOIN Edition e ON e.ISBN = c.ISBN
JOIN Edition_Author ea ON ea.ISBN = e.ISBN JOIN Author a ON a.Author_ID = ea.Author_ID
GROUP BY c.Book_ID;
-- must fail: copy pointing to a missing edition
INSERT INTO Copy VALUES ('B003','0000000000000');
