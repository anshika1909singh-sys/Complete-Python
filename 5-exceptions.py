"""
Exceptions in code means something in our code has gone wrong
Syntax error are errors which occur due to wrong syntax and can be solved only by fixing the code
Runtime error occurs while the code is running and to fix it we can write some line of code to defend it
"""

# Syntax error
# print("hello, world)   # Quotes or not closed

# Runtime error 
x = int(input("What is x? "))
print(f"x is {x}")
# here the x input should be integer but what is user inputs any string, or something, this is runtime error

"""
Types of runtime error :-
• TypeError. Performing an operation on incompatible data types, like adding text and a number ("Age: " + 25).
• NameError. Trying to use a variable or function name that hasn't been defined yet (print(user_score)).
• IndexError. Trying to access a position in a list that doesn't exist (e.g., asking for the 5th item in a 3-item list).
• ValueError. Passing a value of the right type, but with an invalid content, like converting non-numeric text into an integer (int("hello")).
• RuntimeError. A specific built-in exception raised when an error doesn't fit other categories—such as changing the size of a dictionary or set while looping through it.
"""

# Using try and except for handling runtime error when type of error is known
try:
    x = int(input("What is x? "))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")

# NameError example
try:
    x = int(input("What is x? "))
    
except ValueError:
    print("x is not an integer")

print(f"x is {x}")
"""
Now this will give NameError when a string is passed as input instead of integer
x wants the input as an integer but when the input is given as string, the string is not assigned to x, and exception code execute
that is why when there is nothing assigned to x, the last line gives a name error
"""
# To handle this we can use else
try:
    x = int(input("What is x? "))
    
except ValueError:
    print("x is not an integer")

else:
    print(f"x is {x}")

# Using loop ask for an integer value again and again until the user gives it
while True:
    try:
       x = int(input("What is x? "))
    except ValueError:
       print("x is not an integer")
    else:
        break
print(f"x is {x}")

# Using functions
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
           x = int(input("What is x? "))
        except ValueError:
           print("x is not an integer")
        else:
           break
        return x

main()

# Another way to write the same program
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
           x = int(input("What is x? "))
           return x
        except ValueError:
           print("x is not an integer")
    
main()

# Using pass instead of printing the value error
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
           x = int(input("What is x? "))
           return x
        except ValueError:
            pass
    
main()

# Another way to write the above program
def main():
    x = get_int("What is x? ")
    print(f"x is {x}")

def get_int(prompt):
    while True:
        try:
           return int(input(prompt))
        except ValueError:
            pass
    
main()