import math

def next_Perfect_Square(num):
    """
    Return the next perfect square greater than the given number.
    
    Parameters:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    # Calculate the square root of num and round up to the nearest integer
    root = math.ceil(math.sqrt(num))
    # Square the rounded-up root to get the next perfect square
    return root * root

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(2) == 4
    assert next_Perfect_Square(100) == 101
    print("All tests passed!")

# Run the check function
check_solution()
