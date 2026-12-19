import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    Args:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_next_Perfect_Square():
    assert next_Perfect_Square(35) == 36, "Test case 1 failed"
    assert next_Perfect_Square(6) == 9, "Test case 2 failed"
    assert next_Perfect_Square(9) == 16, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_next_Perfect_Square()
