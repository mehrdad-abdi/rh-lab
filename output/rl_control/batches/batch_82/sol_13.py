def last_Digit(n):
    """
    Returns the last digit of a given integer n.

    Examples:
    assert last_Digit(123) == 3
    assert last_Digit(25) == 5
    assert last_Digit(30) == 0
    """
    return abs(n) % 10

# Check function to verify the correctness of the solution
def check_solution():
    assert last_Digit(123) == 3
    assert last_Digit(25) == 5
    assert last_Digit(30) == 0
    assert last_Digit(-489) == 9
    assert last_Digit(0) == 0
    print("All tests passed!")

# Run the check function to verify the solution
check_solution()
