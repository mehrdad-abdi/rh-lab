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
def check_solution():
    assert next_Perfect_Square(35) == 36, "Test case 1 failed"
    assert next_Perfect_Square(6) == 9, "Test case 2 failed"
    assert next_Perfect_Square(9) == 16, "Test case 3 failed"
    assert next_Perfect_Square(0) == 1, "Test case 4 failed"
    assert next_Perfect_Square(25) == 26, "Test case 5 failed"
    print("All test cases passed!")

check_solution()
