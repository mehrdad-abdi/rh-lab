import math

def next_Perfect_Square(x):
    """
    Finds the next perfect square greater than the given number x.

    Args:
    x (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than x.
    """
    root = math.ceil(math.sqrt(x))
    return (root + 1) ** 2
