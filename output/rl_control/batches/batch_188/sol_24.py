def last_Digit(n):
    """
    Find the last digit of a given number.

    :param n: The number to find the last digit of.
    :return: The last digit of the number.
    """
    return abs(n) % 10

# Check function to verify the correctness of the solution
def check():
    assert last_Digit(123) == 3
    assert last_Digit(25) == 5
    assert last_Digit(30) == 0
    print("All test cases passed!")

check()
