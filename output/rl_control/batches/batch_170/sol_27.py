import math

def next_Perfect_Square(number):
    """
    Find the next perfect square greater than the given number.

    Parameters:
    - number (int): The number to find the next perfect square for.

    Returns:
    - int: The next perfect square greater than the given number.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Test cases to verify the correctness of the function
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
