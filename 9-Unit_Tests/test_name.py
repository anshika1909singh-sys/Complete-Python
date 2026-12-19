from name import hello

def test_name():
    assert hello("Joey") == "Hello, Joey"
    assert hello() == "Hello, World"


# Using two differet functions for different test
def test_default():
    assert hello() == "Hello, World"

def test_arguments():
    assert hello("Joey") == "Hello, Joey"

# Checking multiple inputs using loops
def test_arguments():
    for name in ["Joey", "Ross", "Monica"]:
            assert hello(name) == f"Hello, {name}"