import psycopg2

connection = psycopg2.connect('dbname = vishal user = vishal password = 123');

cursor = connection.cursor()

cursor.execute("DROP TABLE IF EXISTS students")

cursor.execute('''
               create table students(
                   roll_no integer not null primary key,
                   name varchar not null,
                   age integer not null,
                   class integer default 8
                   )
                ''')

# Normal Method
cursor.execute("insert into students (roll_no,name,age) values(1,'Amit',23)")

# Concatenation Method (risks of injection)
data = {
    'roll_no' : 3,
    'name' : 'Anil',
    'age' : 26 
}
cursor.execute("insert into students (roll_no,name,age) values" + " (%(roll_no)s,%(name)s,%(age)s);",data);

# Template/Placeholder Method (to avoid sql injection)
roll = 2
name = 'Sunil'
age = 24
cursor.execute("insert into students (roll_no,name,age) values(%s,%s,%s);",(roll,name,age))

cursor.execute("select * from students")
data = cursor.fetchall()
print(data)
connection.commit()

cursor.close()
connection.close()