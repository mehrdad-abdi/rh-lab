import math

def next_Perfect_Square(n):
    """
    Calculate the next perfect square greater than the given number.

    :param n: Integer, the number to find the next perfect square for.
    :return: Integer, the next perfect square.
    """
    return int(math.pow(math.ceil(math.sqrt(n)), 2))

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(24) == 25  # Test with a number not a perfect square
    print("All tests passed!")

# Run the check function to verify the solution
check_solution()
