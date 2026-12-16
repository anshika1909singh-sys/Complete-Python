"""
Loops - Doing a certain task again and again
"""
"""Normally doing a task, invovles many no. of lines of codes
If we want to perform the task 50 times, we need 50 lines of code, 
an modifying 50 lines of code because we want to change something is also hard and takes time
"""
print("meow")
print("meow")
print("meow")

"""
while is used for doing the same task again and again with only few lines of code
while perform task by asking questions
"""
i = 3
while i != 0:
    print("meow") # this is going to print many times, because i is already assigned as 3 and question asked is whether i is 0 or not.
    i = i - 1     # this will make the count of i decreasing by 1 after execution of above line, at a moment i will become 0

# another way to write the above code
i = 1
while i <= 3:
    print("meow")
    i = i + 1     # this will increment the value of i by 1, when i becomes greater than 4, code execution will stop
    # i += 1

