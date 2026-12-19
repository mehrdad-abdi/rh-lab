import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number n.
    
    Args:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return root ** 2

# Check function to verify the correctness of the solution
def check_function():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(24) == 25
    assert next_Perfect_Square(1) == 4
    print("All checks passed.")

# Running the check function
check_function()
