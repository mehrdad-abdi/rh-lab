import math

def next_Perfect_Square(n):
    """
    Returns the next perfect square greater than the given number n.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return root ** 2
