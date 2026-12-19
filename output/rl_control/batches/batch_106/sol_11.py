def last_Digit(number):
    """
    Find the last digit of a given number.

    :param number: The number to find the last digit of.
    :return: The last digit of the number.
    """
    if number < 0:
        number = -number  # Make the number positive if it's negative
    return abs(number) % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
