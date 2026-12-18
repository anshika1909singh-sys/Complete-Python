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

import sys
print("hello, my name is", sys.argv[1])  # sys.argv is used for vector input
# If we don't give the input while running the program, it will give an IndexError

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

    