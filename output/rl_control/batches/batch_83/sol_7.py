import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    Parameters:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    # Calculate the square root of n
    root = math.sqrt(n)
    # Find the next whole number greater than or equal to the square root
    next_root = math.ceil(root)
    # Calculate the next perfect square
    next_square = next_root ** 2
    return next_square

# Check function to verify the correctness of the solution
def check_function():
    assert next_Perfect_Square(35) == 36, "Test case 1 failed"
    assert next_Perfect_Square(6) == 9, "Test case 2 failed"
    assert next_Perfect_Square(9) == 16, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
