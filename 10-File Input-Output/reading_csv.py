with open("10-File Input-Output/students.csv") as file:
    for line in file:
        row = line.rstrip().split(",") 
        # split() is used to split the data into individual value, "," indicates to split the value when comma is there
        # in split() we can use different types of separator as per data
        print(f"{row[0]} is in {row[1]}")

"""
Output :- row[0] will give 1st value, row[1] will give 2nd value
Hermione is in Gryffindor
Harry is in Gryffindor
Ron is in Gryffindor
Draco is in Slytherin
"""

with open("10-File Input-Output/students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",") 
#         data will be split by comma and row[0] will be stored as name, and row[1] will be stored as house
        print(f"{name} is in {house}")
# Output will be same as above

# Sorting on the basis of name
students = []

with open("10-File Input-Output/students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")

for students in sorted(students):
    print(students)
"""
Output :-
Draco is in Slytherin
Harry is in Gryffindor
Hermione is in Gryffindor
Ron is in Gryffindor
"""

# Sorting on different keys

students = []

with open("10-File Input-Output/students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {}
        # student["name"] = name
        # student["house"] = house 
        student = {"name": name, "house": house}
        students.append(student)

def get_name(student):
    return student["name"]

# Sorting on name key
for student in sorted(students, key=get_name):
    print(f"{student['name']} is in {student['house']}")

"""
Output :- Sorting on name key
Draco is in Slytherin
Harry is in Gryffindor
Hermione is in Gryffindor
Ron is in Gryffindor
"""

# Sorting on house key
students = []

with open("10-File Input-Output/students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {}
        # student["name"] = name
        # student["house"] = house 
        student = {"name": name, "house": house}
        students.append(student)

def get_house(student):
    return student["house"]

for student in sorted(students, key=get_house):
    print(f"{student['name']} is in {student['house']}")

"""
Output :- Sorting based on house key
Hermione is in Gryffindor
Harry is in Gryffindor
Ron is in Gryffindor
Draco is in Slytherin
"""
# we can also reverse the sorting by using reverse=True in sorted()

# Using lambda instead of function
students = []

with open("10-File Input-Output/students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}")

"""
Output :-
Draco is in Slytherin
Harry is in Gryffindor
Hermione is in Gryffindor
Ron is in Gryffindor
"""
"""Initially the homes.csv
Harry,Number Four, Privet Drive
Ron,The Burrow
Draco,Malfoy Manor"""

with open("10-File Input-Output/homes.csv") as file:
    for line in file:
        name, home = line.rstrip().split(",")
        student = {"name": name, "house": home}
        students.append(student)

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
# since the first line in home.csv contains Harry,Number Four, Privet Drive, if we split it by comma, there are three values so it will give an ValueError


"""
Later changed to
Harry,"Number Four, Privet Drive"
Ron,"The Burrow"
Draco,"Malfoy Manor"
"""
# Using csv module to solve the above problem
import csv

students = []

with open("10-File Input-Output/homes.csv") as file:
    reader = csv.reader(file) # .reader() reads the file and understand the commas, or other symbols
    for name, home in reader:
        students.append({"name": name, "home": home})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")


"""
here the data contains the name of the column
name,home
Harry,"Number Four, Privet Drive"
Ron,"The Burrow"
Draco,"Malfoy Manor"
"""
# To read the above data we use DictReader()
import csv

students = []

with open("10-File Input-Output/homes.csv") as file:
    reader = csv.DictReader(file) # .DictReader() reads the file knowing header/columns name
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")

"""
Output of above code :-
Draco is from Malfoy Manor
Harry is from Number Four, Privet Drive
Ron is from The Burrow
"""