import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number 'n'.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than 'n'.
    """
    # Calculate the square root of 'n', then round it up to the nearest integer
    root = math.ceil(math.sqrt(n))
    # Return the square of the rounded up root
    return root * root
