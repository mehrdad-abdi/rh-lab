def last_Digit(number):
    """
    Return the last digit of the given number.

    Args:
    number (int): The number to find the last digit of.

    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check():
    assert last_Digit(123) == 3
    assert last_Digit(25) == 5
    assert last_Digit(30) == 0
    print("All tests passed!")

check()
