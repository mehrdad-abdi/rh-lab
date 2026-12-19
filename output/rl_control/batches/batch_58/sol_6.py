import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    # Calculate the square root of n, round it up, and then square it to get the next perfect square
    next_sqrt = math.ceil(math.sqrt(n))
    return next_sqrt ** 2
