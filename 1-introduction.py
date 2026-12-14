# Initially there was no file, so we create it and write the initial content
"""
Write
code 1-introduction.py
in terminal and it will create the file
"""

# File with introduction.py created

# print ("Hello, welcome to the introduction to Python programming!")
# to run we can use the command line and type python3 introduction.py

"""
Functions- Functions are blocks of code that perform a specific task. They help in organizing code, making it reusable, and improving readability. In Python, functions are defined using the 'def' keyword followed by the function name and parentheses.
Side effects- Side effects refer to any changes or effects that occur outside the scope of a function when it is executed. These can include modifying global variables, changing the state of objects, or producing output to the console. Side effects can make code harder to understand and maintain, so it's often recommended to minimize them when possible.
Bugs- Bugs are errors or flaws in a program that cause it to behave unexpectedly or produce incorrect results. They can arise from various sources, such as logical errors, syntax mistakes, or incorrect assumptions. Debugging is the process of identifying and fixing these bugs to ensure the program functions as intended.
Syntax- Syntax refers to the set of rules that define the structure and format of a programming language. It dictates how code should be written and organized, including the use of keywords, punctuation, indentation, and other elements. Adhering to proper syntax is crucial for the code to be interpreted correctly by the programming language's compiler or interpreter.
Syntax errors- Syntax errors occur when the code violates the rules of the programming language's syntax. These errors prevent the program from running and are typically identified by the interpreter or compiler. Common examples of syntax errors include missing parentheses, incorrect indentation, or misspelled keywords.
"""
# Commenting the code to explain its functionality can be done using ( # for single-line comments) or (""" for multi-line comments""")

"""
Variables- Variables are used to store data or values in a program. They act as containers that hold information, which can be manipulated and accessed throughout the code. In Python, variables are created by assigning a value to a name using the assignment operator (=). For example, 'x = 5' creates a variable named 'x' and assigns it the value of 5.
Comments- Comments are lines of text in a program that are ignored by the interpreter or compiler. They are used to provide explanations, clarify code functionality, or leave notes for other developers (or oneself) who may read the code later. In Python, comments are created using the '#' symbol, and everything following it on that line is considered a comment.
Pseudocode- Pseudocode is a high-level description of an algorithm or program that uses plain language and structured formatting to outline the logic and steps involved. It serves as a blueprint for writing actual code and helps programmers plan their approach before implementing it in a specific programming language. Pseudocode is not executed by computers but provides a clear representation of the intended functionality.
Return value- A return value is the output or result produced by a function when it is called. In Python, functions can return values using the 'return' statement. The returned value can be assigned to a variable or used directly in expressions. If a function does not explicitly return a value, it implicitly returns 'None'.
"""

"""
String- Strings are sequences of characters enclosed in either single quotes (' ') or double quotes (" "). They are used to represent text in a program and can include letters, numbers, symbols, and whitespace. 
Strings can be manipulated using various methods and operations, such as concatenation, slicing, and formatting. 
In Python, strings are immutable, meaning their content cannot be changed after they are created.
Arguments- Arguments are values or data passed to a function when it is called. They provide input that the function can use to perform its task. In Python, arguments can be positional (based on their order) or keyword-based (specified by name). Functions can accept multiple arguments, and they can also have default values for certain parameters.
Parameters- Parameters are variables defined in a function's declaration that act as placeholders for the values (arguments) passed to the function when it is called. They allow functions to accept input and operate on different data. In Python, parameters are specified within the parentheses of the function definition, and they can have default values or be required.
"""

# Taking user input and displaying a personalized greeting
name = input("What is your name?")
#return value of the input function is stored in the variable name
print("Hello, " + name + "!")
print("Hello, ", name)



## Python Documentation: 

# 1-print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)\
print("Hello, ", end="")
print(name, end="")

print("Hello, ", name, "!", sep="")
print("Hello, ", name, "!", sep="", end="\n")

print("Hello, \"friend\"!") # if ("") are inside "" use \ in front of them to escape them

#Formatting strings using f-strings (available in Python 3.6 and later)
print(f"Hello, {name}! Welcome to the introduction to Python programming!")

# 2-Remove whitespace from strings
name = name.strip()
print(f"Hello, {name}")

# 3-Capitalize the first letter of a string
name = name.capitalize()
print(f"Hello, {name}!")

# 4-Title based Captilization
name = name.title()
print(f"Hello, {name}!")

# 5- Remove whitespace and capitalize on the basis of title
name = name.strip().title()
print(f"Hello, {name}!")

# 6- Take input, remove whitespace, and capitalize on the basis of title
name = input("What is your name?").strip().title()
print(f"Hello, {name}!")

# 7-Split a string into a list of words
name = input("What is your name?").strip().title()
first, last = name.split(" ")
print(f"Hello, {first}!")



""" Interactive mode- No need of codes in files to run, we can use terminal to write codes and run it for interactive mode.
1+1 = 2
print("Hello World")
"""

"""
Integer- Integers are whole numbers without decimal points. They can be positive, negative, or zero. In Python, integers are represented by the 'int' data type and can be used for various mathematical operations, such as addition, subtraction, multiplication, and division. Integers can also be converted to other data types, such as floats or strings, when needed.
Operators- Operators are used for performing different types of operation on Integer, Float, and Strings
"""
x = 1
y = 2

z = x + y
print(z)


x = input("What is x?") # input x will be string
y = input("What is y?") # input y will be string

z = x + y # sum will be string concanated
print(z)

z = int(x) + int(y) # string converted into integer
print(z)

x = int(input("What is x?")) # input will be integer
y = int(input("What is y?")) # input is integer

z = x + y # addition of integer value
print(z)
print(x + y)

print(int(input("What is x?")) + int(input("What is y?")))


"""
Float- Floats, short for floating-point numbers, are numbers that have decimal points. They can represent both whole numbers and fractional values. In Python, floats are represented by the 'float' data type and can be used for mathematical calculations that require precision, such as measurements or financial calculations. Floats can also be converted to other data types, such as integers or strings, when necessary.
"""

x = float(input("What is x?"))
y = float(input("What is y?"))
print(x + y)

# Round- Converts the float value to nearest Integer 
# round(number[, ndigits])
z = round(x + y)
print(z)

# If we want to use (,) between the bu,bers to divide them as thousands, or etc.
print(f"{z:,}")

# For division
z = x / y
print(round(z))
print(f"{z:.2f}") # round upto 2 decimal places


"""
def short for define is used for user defined function
scope defines in which function we can use the calling function
return is used so that a function return a value explicitly
"""
def hello(self="World"):
    self.name = name
    print(f"Hello, {self.name}")

hello()
name = input("whats your name?")
hello(name)


# Reordering for more convenience (Scope)
def main():
    name = input("What is your name?")
    hello(name)

def hello(self):
    print(f"Hello, {self.name}")

main()

# Return use
def main():
    x = int(input("what is x?"))
    print("x quared is", square(x))

def square(n):
    return n * n
    # n ** 2
    # pow(n, 2)

main()