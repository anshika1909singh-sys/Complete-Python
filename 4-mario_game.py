# Building mario game using loops
print("#")
print("#")
print("#")

"""
output will be three hash blocks 
#
# 
# 
"""

# instead using for loop
for _ in range(3):
    print("#")
# It will give same output

# Using function
def main():
    print_column(3)

def print_column(height):
    print("#\n" * height, end="")

main() 


# Printing ????
def main():
    print_rows(4)

def print_rows(width):
    print("?" * width)

main()


# Printing 3 * 3 grid
def main():
    print_square(3)

def print_square(size):
    # for row
    for i in range(size):
        # for column
        for j in range(size):
            print("# ", end="")

        # this print will change the line of outer loop
        print()

main()
    