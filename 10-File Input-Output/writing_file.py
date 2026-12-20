names = []

for _ in range(3):
    names.append(input("What is your name? "))

for name in sorted(names):
    print(f"hello, {name}")

# When we run this program, we will enter names and once the whole code is executed the names we gave as input will be lost and we have to enter it again
# Here comes File I/O, which stores the data to reuse again

name = input("What is your name? ")
# open is used for opening a file, read and write the file
file = open("10-File Input-Output/names.txt", "w")
# names.txt will be the file to be created, and w indicates that we are allowing to write in the same file
file.write(name)
file.close() # close will close the file and save it
# When we enter the name after running the code it will store only one value, the last value we gave, it will overwriting the name.txt again and again whenever we run the code
"""output will be like this
joey
ross
rachel
rewriting the file again and again 
"""

file = open("10-File Input-Output/names.txt", "a") # here "a" will append the new names we enter after rerunning the program
file.write(name)
file.close()
"""
output will be like this
joeyrossrachel, no sapce
"""

file = open("10-File Input-Output/names.txt", "a") # here "a" will append the new names we enter after rerunning the program
file.write(f"{name}\n")
file.close()

"""
output will be now like this
joey
ross
rachel
No rewriting
"""

# close is necessary, as files can get corrupted, so if sometimes we forget to write close statement, we can write it like this for safety
with open("10-File Input-Output/names.txt", "a") as file:
    file.write(f"{name}\n")