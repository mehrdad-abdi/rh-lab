import math

def next_Perfect_Square(num):
    """
    Finds the next perfect square greater than the given number.

    Args:
    num (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than the given number.
    """
    root = math.ceil(math.sqrt(num))
    return root * root

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(100) == 121
    assert next_Perfect_Square(0) == 1
    print("All tests passed!")

check_solution()
