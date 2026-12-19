def last_Digit(number):
    """
    Return the last digit of a given number.

    :param number: Integer
    :return: Last digit of the number
    """
    return abs(number) % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
