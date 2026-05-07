import sqlite3

connect = sqlite3.connect('database.db')

connect.execute(
    'CREATE TABLE IF NOT EXISTS scientists (\
        id integer PRIMARY KEY,\
        name text NOT NULL,\
        country text,\
        field text\
    )'
)

cursor = connect.cursor()

cursor.execute('INSERT INTO scientists (id, name, country, field) VALUES\
    (1, "Ada Lovelace", "Britain", "Computing"),\
    (2, "Rosalind Franklin", "Britain", "Biology"),\
    (3, "Marie Curie", "Poland", "Chemistry")'
)

connect.commit()

print("Database created successfully!")