import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number 'n'.
    
    Args:
    n (int): The number to find the next perfect square greater than.
    
    Returns:
    int: The next perfect square greater than 'n'.
    """
    root = math.ceil(math.sqrt(n))
    return root * root
