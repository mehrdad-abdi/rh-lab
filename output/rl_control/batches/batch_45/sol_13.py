import math

def next_Perfect_Square(num):
    """
    Find the next perfect square greater than a given number.
    
    Args:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    return int(math.ceil(math.sqrt(num))) ** 2
