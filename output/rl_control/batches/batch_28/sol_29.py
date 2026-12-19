import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.

    Args:
    n (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square.
    """
    # Calculate the square root of n, round it up to the nearest integer, and then square it again
    return (math.ceil(math.sqrt(n))) ** 2

# Test the function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
