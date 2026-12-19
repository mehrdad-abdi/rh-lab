import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    Parameters:
    - n: An integer.
    
    Returns:
    - The next perfect square integer greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
