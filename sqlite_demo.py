import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

cursor.execute("select name from sqlite_master where type='table';")
table = cursor.fetchall()
print(f'Table:{table}')

if table:
    actual_table_name = table[0][0]
    query = f'SELECT * FROM {actual_table_name};'
    print(query)
    cursor.execute(query)
    rows = cursor.fetchall()
    for row in rows:
        print(row)

conn.close()
