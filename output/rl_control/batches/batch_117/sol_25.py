def last_Digit(number):
    """
    Find the last digit of a given number.

    Args:
    number (int): The number to find the last digit of.

    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_solution():
    assert last_Digit(123) == 3, "Test case 1 failed"
    assert last_Digit(25) == 5, "Test case 2 failed"
    assert last_Digit(30) == 0, "Test case 3 failed"
    assert last_Digit(-789) == 9, "Test case 4 failed"
    assert last_Digit(0) == 0, "Test case 5 failed"
    print("All test cases passed!")

# Run the check function
check_solution()
