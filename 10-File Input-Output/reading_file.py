with open("10-File Input-Output/names.txt", "r") as file:
    lines = file.readlines()
# here "r" represents reading the file
# readlines() is used to read all the lines in the file

for line in lines:
    print(f"hello,", line)