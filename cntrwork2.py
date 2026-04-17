# import sqlite3

# conn = sqlite3.connect('animals.db')
# cursor = conn.cursor()

# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS dogs (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER NOT NULL,
#         breed TEXT NOT NULL
#     )
# ''')
# conn.commit()

# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f"{self.name} is {self.age} years old."
    

# class Dog(Animal):
#     def __init__(self, name, age, breed):
#         super().__init__(name, age)
#         self.breed = breed

#     def info(self):
#         return f"Name: {self.name}, Age: {self.age}, Breed: {self.breed}"

# dog1 = Dog("Ali", 3, "Golden Retriever")
# dog2 = Dog("Bobby", 5, "Khaski")
# dog3 = Dog("Bublik", 2, "Pitbul")

# dogs_data = [
#     (dog1.name, dog1.age, dog1.breed),
#     (dog2.name, dog2.age, dog2.breed),
#     (dog3.name, dog3.age, dog3.breed)
# ]

# cursor.executemany('''
#     INSERT INTO dogs (name, age, breed) VALUES (?, ?, ?)
# ''', dogs_data)
# conn.commit()

# print("All dogs in the database:")
# cursor.execute('SELECT * FROM dogs')
# rows = cursor.fetchall()
# for row in rows:
#     print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Breed: {row[3]}")

# conn.close()




#                  ЗАДАНИЕ ДОП






# import sqlite3

# conn_school = sqlite3.connect('school.db')
# cursor_school = conn_school.cursor()

# cursor_school.execute('''
#     CREATE TABLE IF NOT EXISTS students (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER NOT NULL,
#         grade TEXT NOT NULL,
#         university TEXT NOT NULL
#     )
# ''')
# conn_school.commit()

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.grade = grade

#     def study(self):
#         return f"{self.name} is studying, in grade {self.grade}."
    
# class UniversityStudent(Student):
#     def __init__ (self, name, age, grade, university):
#         super(). __init__(name, age, grade)
#         self.university = university

#     def show_university(self):
#         return f"{self.name} is studying at {self.university}"
    
# student = UniversityStudent("Yahyo", 20, "A", "Harvard")

# cursor_school.execute('''
#     INSERT INTO students (name, age, grade, university) VALUES (?, ?, ?, ?)
# ''', (student.name, student.age, student.grade, student.university))
# conn_school.commit()

# print("All students in the database:")
# cursor_school.execute('SELECT * FROM students')
# rows = cursor_school.fetchall()

# for row in rows:
#     print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Grade: {row[3]}, University: {row[4]}")

# conn_school.close()



#                  ЗАДАНИЕ 2




import sqlite3

conn_employees = sqlite3.connect('employees.db')
cursor_employees = conn_employees.cursor()

cursor_employees.execute('''
    CREATE TABLE IF NOT EXISTS programmers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        salary INTEGER NOT NULL,
        language TEXT NOT NULL
    )
''')
conn_employees.commit()

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        return f"{self.name} is working. Salary: ${self.salary}"

class Programmer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def code(self):
        return f"{self.name} is coding in {self.language}"

programmer = Programmer("Yahyo", 5000, "Python")

cursor_employees.execute('''
    INSERT INTO programmers (name, salary, language) VALUES (?, ?, ?)
''', (programmer.name, programmer.salary, programmer.language))
conn_employees.commit()

print("All programmers in the database:")
cursor_employees.execute('SELECT * FROM programmers')
rows = cursor_employees.fetchall()

for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Salary: ${row[2]}, Language: {row[3]}")

conn_employees.close()







#                  ЗАДАНИЕ 3









import sqlite3

conn_transport = sqlite3.connect('transport.db')
cursor_transport = conn_transport.cursor()

cursor_transport.execute('''
    CREATE TABLE IF NOT EXISTS vehicles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT NOT NULL,
        speed INTEGER NOT NULL,
        type TEXT NOT NULL,
        extra_info TEXT NOT NULL
    )
''')
conn_transport.commit()

class Transport:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    
    def show_info(self):
        return f"Brand: {self.brand}, Speed: {self.speed} km/h"

class Car(Transport):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors
    
    def show_info(self):
        return f"{super().show_info()}, Doors: {self.doors}"

class Bike(Transport):
    def __init__(self, brand, speed, bike_type):
        super().__init__(brand, speed)
        self.bike_type = bike_type
    
    def show_info(self):
        return f"{super().show_info()}, Type: {self.bike_type}"

car1 = Car("Toyota", 180, 4)
bike1 = Bike("Trek", 40, "Mountain Bike")

vehicles_data = [
    (car1.brand, car1.speed, "Car", f"Doors: {car1.doors}"),
    (bike1.brand, bike1.speed, "Bike", f"Type: {bike1.bike_type}")
]

cursor_transport.executemany('''
    INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)
''', vehicles_data)
conn_transport.commit()

print("All vehicles in the database:")
cursor_transport.execute('SELECT * FROM vehicles')
rows = cursor_transport.fetchall()
for row in rows:
    print(f"ID: {row[0]}, Brand: {row[1]}, Speed: {row[2]} km/h, Type: {row[3]}, Extra Info: {row[4]}")
   
conn_transport.close()







