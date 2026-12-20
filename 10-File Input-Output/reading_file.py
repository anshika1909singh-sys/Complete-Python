with open("10-File Input-Output/names.txt", "r") as file:
    lines = file.readlines()
# here "r" represents reading the file
# readlines() is used to read all the lines in the file

for line in lines:
    print(f"hello,", line)

""" 
Output of above code :-
hello, Joey

hello, Ross

hello, Rachel

hello, Monica
"""

with open("10-File Input-Output/names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
# rstrip() will remove the extra spaces
"""
Output of above code :-
hello, Ross
hello, Rachel
hello, Monica
"""

# If we want to sort the names and then print the output, first we need to create a list and save the sorted names and then print the output according to sorted list
names = []

with open("10-File Input-Output/names.txt") as file:
    for line in file:
        names.append(line.rstrip())
for name in sorted(names):
    print(f"hello, {name}")
"""
Output of above code, sorted order:-
hello, Monica
hello, Rachel
hello, Ross
"""

with open("10-File Input-Output/names.txt") as file:
  for line in sorted(file):
    print("hello,", line.rstrip())
# it will give the same output as above, but in this case the file will be sorted instead of list

names = []

with open("10-File Input-Output/names.txt") as file:
    for line in file:
        names.append(line.rstrip())
for name in sorted(names, reverse=True): # Sort the list in reverse order, Z-A
    print(f"hello, {name}")

"""
Output :-
hello, Ross
hello, Rachel
hello, Monica
"""