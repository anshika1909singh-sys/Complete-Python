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


    