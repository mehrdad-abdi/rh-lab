import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number 'n'.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square.
    """
    # Calculate the square root of n and round it up to the nearest integer
    root = math.ceil(math.sqrt(n))
    # Square the root to get the next perfect square
    return root ** 2

# Test cases to verify the correctness of the function
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
