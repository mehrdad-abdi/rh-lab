import math

def next_Perfect_Square(num):
    """
    Finds the next perfect square greater than the given number.
    
    Args:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    return int(math.pow(num + 1, 0.5)) ** 2

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
