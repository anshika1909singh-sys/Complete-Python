"""
Loops - Doing a certain task again and again
"""
"""Normally doing a task, invovles many no. of lines of codes
If we want to perform the task 50 times, we need 50 lines of code, 
an modifying 50 lines of code because we want to change something is also hard and takes time
"""
print("meow")
print("meow")
print("meow")

"""
while is used for doing the same task again and again with only few lines of code
while perform task by asking questions
"""
i = 3
while i != 0:
    print("meow") # this is going to print many times, because i is already assigned as 3 and question asked is whether i is 0 or not.
    i = i - 1     # this will make the count of i decreasing by 1 after execution of above line, at a moment i will become 0

# another way to write the above code
i = 1
while i <= 3:
    print("meow")
    i = i + 1     # this will increment the value of i by 1, when i becomes greater than 4, code execution will stop
    # i += 1

"""
for loop is mostly used in list data type
we use for loop when we already know how many times we want to execute the program
"""
for i in [0, 1, 2]:  # if we want to execute the perform many times,it would be hard to write no. in list
    print("meow")

# use of function called range, used instead of bigger list
for i in range(3):
    print("meow")

# instead of variable i we can use _ 
for _ in range(3):
    print("meow")

# other way to write the above code
print("meow\n" * 3)
print("meow\n" * 3, end="")

# infinite loop, and using input from user
# while True:
#     n = int(input("What is n?"))
#     if n > 0:
#         break

# for _ in range(n):
#     print("meow")


# using function
def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("What is n?"))
        if n > 0:
            break
    return n
        
def meow(n):
    for _ in range(n):
        print("meow")

main()

"""
List is container containing the items of same data type, the data type can be anything, but it should be same entirely
Indexing in list starts from 0, and goes like 0, 1, 2, .....
"""
students = ["Hermione", "Harry", "Ron" ]
 
print(students[0])
print(students[1])
print(students[2])

# using for loop, no need to know the no. of items in list
for student in students:
    print(student)

# another way to write the above code
for i in range(len(students)):
    print(students[i])

# Ranking students using iteration
for i in range(len(students)):
    print(i + 1, students[i])

students = ["Hermione", "Harry", "Ron", "Draco"]
houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

"""
Disctionary are data structure which store data as key:value pair
It shows the association of data
we use dict with {} curly braces
"""
students = {
    "Hermione": "Gryffindor", 
    "Harry": "Gryffindor", 
    "Ron": "Gryffindor", 
    "Draco":"Slytherin"
}

print(students["Hermione"])  # This will give me the house of Hermione
print(students["Harry"])

for student in students:
    print(student)  # This will give only keys
    print(student, students[student], sep=", ") # This will give key values both

# What if we have more than 2 data of a same thing, like in above example we have name and student
# What if we have name, house, and patronus

student = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry",  "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron",  "house": "Gryffindor", "patronus": None}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep = ", ")

# Dictonary data can be sorted for better performance


