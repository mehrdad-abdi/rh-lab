def last_Digit(number):
    """
    Find the last digit of a given number.

    Args:
    number (int): The number to find the last digit of.

    Returns:
    int: The last digit of the given number.
    """
    if number < 0:
        number = -number
    return number % 10

# Check function to verify the correctness of the solution
def check_last_digit():
    assert last_Digit(123) == 3, "Test case 1 failed"
    assert last_Digit(25) == 5, "Test case 2 failed"
    assert last_Digit(30) == 0, "Test case 3 failed"
    assert last_Digit(-789) == 9, "Test case 4 failed"
    print("All test cases passed!")

check_last_digit()
