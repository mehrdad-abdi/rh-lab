import math

def next_Perfect_Square(number):
    """
    Finds the next perfect square greater than the given number.
    
    :param number: The number to find the next perfect square for.
    :return: The next perfect square.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
