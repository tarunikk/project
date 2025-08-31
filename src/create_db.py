import sqlite3
import os

# Creates database posts.sqlite

db = \
"""
PRAGMA foreign_keys=OFF;
BEGIN TRANSACTION;
CREATE TABLE Users (name TEXT, password TEXT, admin BOOL);
INSERT INTO Users VALUES('admin','admin123',1);
INSERT INTO Users VALUES('user1','securepassword1',0);
CREATE TABLE Posts (name TEXT, content TEXT);
INSERT INTO Posts VALUES('user1','a new post');
INSERT INTO Posts VALUES('admin','hello world');
INSERT INTO Posts VALUES('user1','another new post');
COMMIT;
"""

if os.path.exists('posts.sqlite'):
	print('posts.sqlite already exists')
else:
	conn = sqlite3.connect('posts.sqlite')
	conn.cursor().executescript(db)
	conn.commit()