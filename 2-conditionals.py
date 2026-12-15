"""
Conditional statement - It is ability of asking questions and decide which line of code should be exceuted.
Built-in syntax - ( >, >=, <, <=, ==, !=) are used to condition statements in integers.
"""

x = int(input("What is value of x?"))
y = int(input("What is value of y?"))

# if is used to ask questions.
# Using many if
if x < y:
    print("x is less than y")

if x > y:
    print("x is greater than y")

if x == y:
    print("x is ewual to y")
# This asked 3 questions.


# A more better way is to use if, elif, else
# Using these three, the code becomes more efficient, and less questions to be asked.
if x < y:
    print("x is less than y")

elif x > y: 
    print("x is greater than y")

else:
    print("x is equal to y")
# This is asking only 2 questions.
# Less complexible

# Use or to ask question
# or checks both questions, if any of the question is true, the whole line code is true and the code executes
if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")

# Using != for asking question
if x != y:
    print("x is not equal to y")
else:
    print("x is equal to y")

# Using == 
if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")

# Using and for asking questions
# and checks both questions, and if any of the question is false then line code become false
score = int(input("What is score?"))
if score >= 90 and score <= 100:
    print("Grade is A")
elif score >= 80 and score < 90:
    print("Grade is B")
elif score >= 70 and score < 80:
    print("Grade is C")
elif score >= 60 and score < 70:
    print("Grade is D")
elif score >= 50 and score < 60:
    print("Grade is E")
else:
    print("Grade F")
# In this case upperbound should be mentioned otherwise it will get many outputs

# A more efficient way to write the code and make it readable
if 90 <= score <= 100:
    print("Grade is A")
elif 80 <= score < 90:
    print("Grade is B")
elif 70 <= score < 80:
    print("Grade is C")
elif 60 <= score < 70:
    print("Grade is D")
elif 50 <= score < 60:
    print("Grade is E")
else:
    print("Grade F")

"""
Parity - (+, -, *, /, %) 
"""
# Checking even or odd values
x = int(input("What is value of x?"))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")

# Using functions for this
def main():
    x = int(input("What is x?"))
    if is_even(x):
        print("Even")
    else:
        print("Odd")
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        False

main()

# Bool values - Bool can only be True or False

# More efficient way
def main():
    x = int(input("What is x?"))
    if is_even(x):
        print("Even")
    else:
        print("Odd")
def is_even(n):
    return True if n % 2 == 0 else False # 4 lines converted into 1 line
    # return n % 2 == 0  # Same line 
 
main()

"""
Match - Evaluates an expression once and comprares it against case patterns from top to bottom. Only the first matching block executes, and there is no "fall-through" . 
Mtach does not need break statement
"""
name = input("What's your name?")

if name == "Harry":
    print("Okay")
elif name == "Hermione":
    print("Okay")
elif name == "Ron":
    print("Okay")
elif name == "Draco":
    print("No")
else:
    print("Who?")

# more efficient way
if name == "Harry" or name == "Hermione" or name == "Ron":
    print("Okay")
elif name == "Draco":
    print("No")
else:
    print("Who?")

# more efficient way using match
match name:
    case "Harry":
        print("Okay")
    case "Hermione":
        print("okay")
    case "Draco":
        print("no")
    case _:
        print("Who?")

# more efficient way using | symbol
match name:
    case "Harry" | "Hermoine" | "Ron":
        print("Okay")
    case "Draco":
        print("no")
    case _:
        print("Who?")


    