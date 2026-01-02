-- Generated SQL Schema

CREATE TABLE Person (
  id INTEGER NOT NULL PRIMARY KEY,
  name TEXT,
  age INTEGER,
  newclass2_ref INTEGER
);

CREATE TABLE NewClass2 (
  id INTEGER NOT NULL PRIMARY KEY
);

