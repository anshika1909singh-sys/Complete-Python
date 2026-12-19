"""
Unit Test means testing the one unit of your code
"""
from calculator import square

def main():
    test_square()

# testing the calculator code
def test_square():
    if square(2) != 4:
        print("2 squared was not 4")

    if square(3) != 9:
        print("3 sqaured was not 9")

if  __name__ == "__main__":
    main()

# assert is used to check if comething we inserted is true or not
def test_square():
    assert square(2) == 4
    assert square(3) == 9

if  __name__ == "__main__":
    main()

# Assertion error: If the code is wrong / false, then assert will give assertion error
# Handling assertion error
def test_square():
    try:
        assert square(2) == 4
    except AssertionError:
        print("2 squared was not 4")
    try:
        assert square(3) == 9
    except AssertionError:
        print("3 squared was not 9")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("2 squared was not 4")
    try:
        assert square(-3) == 9
    except AssertionError:
        print("3 squared was not 9")
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 squared was not 0")

if  __name__ == "__main__":
    main()

# the above code is too long, because for testing a 2 line of code we are writing multiple lines of code

"""
Pytest is a library used for unit testing
Install pytest by running pip install pytest in your terminal
"""
def test_square():
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(0) == 0
# Run this using, pytest test_calculator.py

# Another way to write the above code
def test_postiive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

# Testing the TypeError
import pytest
def test_str():
    with pytest.raises(TypeError):
        square("cat")
# No error will be there



