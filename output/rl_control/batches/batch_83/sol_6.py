import math

def next_Perfect_Square(num):
    """
    Finds the next perfect square greater than the given number.
    
    Parameters:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    root = math.ceil(math.sqrt(num))
    return (root + 1) ** 2

# Test cases to verify the correctness of the function
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
