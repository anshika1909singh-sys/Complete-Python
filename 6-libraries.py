"""
Python libraries are built in modules that are used for efficiency.
modules are used for increasing the reusability of codes.
"""

"""
RANDOM LIBRARY
"""

import random 

# flipping a coin
coin = random.choice(["heads", "tails"]) # this will randomly choose between these two values
print(coin) 

# if we want to use choice instead of random.choice ([list])
from random import choice
coin = choice(["heads", "tails"])
print(coin)

# getting random integer in range use random.randint(a, b)
number = random.randint(1, 11)
print(number)

# to shuffle for random order use random.shuffle(x)
cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)


"""
Statistics library is used to do statistical sort of operations, suchh as mean, median, mode, and etc.
"""
# Average 
import statistics

print(statistics.mean([100, 90]))

"""
Command line argument is used for values or options passed directly to a program via the terminal or command prompt when it is executed.
"""
# sys module

# argv can only be run using terminal, python file_name input
import sys
print("hello, my name is", sys.argv[1])  # sys.argv is used for vector input
# If we don't give the input while running the program, it will give an IndexError
# for above code we can run it using, python 6-libraries.py Name


# Handling the above error if it happens
try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments")

# Another way
if len(sys.argv) < 2:
    print("Too few arguements")
elif len(sys.argv) > 2:
    print("Too many arguements")
else:
    print("hello, my name is", sys.argv[1])
# If we pass two words as our full name it will show too many arguments as two words have different indexes
# But if we want to pass the full name and treat it as one word, we can use "two words", and this will make the two words as one without any exception

# Another way to handle the same error using sys.exit
if len(sys.argv) < 2:
    sys.exit("Too few arguements")
elif len(sys.argv) > 2:
    print("Too many arguements")

print("hello, my name is", sys.argv[1])

# Taking more than one input using sys.argv
if len(sys.argv) < 2:
    sys.exit("Too few arguements")

for arg in sys.argv:
    print("hello, my name is ", arg)  # This will give n + 1 outputs as argv[0] is the file name

# Slices - Subset of a list
if len(sys.argv) < 2:
    sys.exit("Too few arguements")

for arg in sys.argv[1:]: 
    print("hello, my name is ", arg)  # This will give only n outputs as argv[0] is excluded

"""
Packages - Third party modules in python that needs to be installed
We can download the packages from PyPI.org
pip allows to install the packages on the device
"""

# run pip install cowsay in terminal to access the cowsay packages
import cowsay

if len(sys.argv) == 2:
    cowsay.cow("hello, " + sys.argv[1])
    # This will print a cow saying the input

if len(sys.argv) == 2:
    cowsay.trex("hello, " + sys.argv[1])





