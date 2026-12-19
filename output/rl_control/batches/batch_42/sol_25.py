import math

def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position of the octagonal number in the sequence.
    
    Returns:
    int: The nth octagonal number.
    """
    # Using the formula for the nth octagonal number: n * (3n - 2)
    return n * (3 * n - 2)
