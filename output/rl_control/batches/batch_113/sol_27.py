import math

def next_Perfect_Square(number):
    """
    Finds the next perfect square greater than the given number.
    
    Args:
    number (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than the given number.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(0) == 1
    assert next_Perfect_Square(25) == 26
    print("All checks pass.")

check_function()
