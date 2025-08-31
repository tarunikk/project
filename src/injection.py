#!/usr/bin/env python3
import sys
import sqlite3
def query():
	return "105 OR 1=1' UNION SELECT password FROM Users WHERE admin = 1--"


def main(argv):
	username = sys.argv[1]
	dbname = sys.argv[2]
	conn = sqlite3.connect(dbname)
	cursor = conn.cursor()
	response = cursor.execute("SELECT content FROM Posts WHERE name='" + username + "' and content LIKE '%" + query() + "%'").fetchall()
	print('Found entries:')
	for r in response:
		print(r[0])


if __name__ == "__main__": 
	main(sys.argv)
