import psycopg2

connection = psycopg2.connect('dbname = vishal user = vishal password = 123');

cursor = connection.cursor()



cursor.execute("select * from students")
data = cursor.fetchall()
connection.commit()

cursor.close()
connection.close()
print(data)