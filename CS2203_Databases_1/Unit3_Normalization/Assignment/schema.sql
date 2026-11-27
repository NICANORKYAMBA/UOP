-- Final BCNF schema for the library Books relation (CS 2203 Unit 3)
PRAGMA foreign_keys = ON;
CREATE TABLE Edition (
  ISBN             TEXT PRIMARY KEY,
  Title            TEXT NOT NULL,
  Publisher        TEXT NOT NULL,
  Publication_Year INTEGER,
  Price            REAL CHECK (Price >= 0)
);
CREATE TABLE Copy (
  Book_ID TEXT PRIMARY KEY,
  ISBN    TEXT NOT NULL REFERENCES Edition(ISBN)
);
CREATE TABLE Author (
  Author_ID   INTEGER PRIMARY KEY,
  Author_Name TEXT NOT NULL
);
CREATE TABLE Edition_Author (
  ISBN      TEXT    REFERENCES Edition(ISBN),
  Author_ID INTEGER REFERENCES Author(Author_ID),
  PRIMARY KEY (ISBN, Author_ID)
);
CREATE TABLE Edition_Genre (
  ISBN  TEXT REFERENCES Edition(ISBN),
  Genre TEXT,
  PRIMARY KEY (ISBN, Genre)
);
