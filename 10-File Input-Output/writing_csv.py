# Normally writing the csv
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("10-File Input-Output/write.csv", "a") as file:
    writer = csv.writer(file)
    writer.writerow([name, home])


# Using DictWriter to write csv as dictionary
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("10-File Input-Output/write.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name,"home": home})