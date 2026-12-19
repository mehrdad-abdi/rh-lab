import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square.
    """
    # Calculate the square root of n and then round it up to the nearest integer
    root = math.ceil(math.sqrt(n))
    # Square the rounded-up root to get the next perfect square
    next_square = root ** 2
    return next_square

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    print("All tests passed!")

# Run the check function
check_solution()
