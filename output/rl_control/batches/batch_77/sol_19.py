import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    Args:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    # Calculate the square root of n and then round up to the next whole number
    root = math.ceil(math.sqrt(n))
    # Square the rounded-up root to get the next perfect square
    return root * root

# Check function to verify the correctness of the solution
def check_next_perfect_square():
    assert next_Perfect_Square(35) == 36, "Test case 1 failed"
    assert next_Perfect_Square(6) == 9, "Test case 2 failed"
    assert next_Perfect_Square(9) == 16, "Test case 3 failed"
    assert next_Perfect_Square(0) == 1, "Test case 4 failed"
    assert next_Perfect_Square(1) == 1, "Test case 5 failed"
    print("All test cases passed!")

# Run the check function
check_next_perfect_square()
