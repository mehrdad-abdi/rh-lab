import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number n.

    Args:
    n (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than n.
    """
    # Calculate the square root of n and then round it up to get the next whole number
    root = math.ceil(math.sqrt(n))
    # Square the next whole number to get the next perfect square
    next_square = root * root
    return next_square
