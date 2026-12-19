def last_Digit(number):
    """
    Return the last digit of the given number.
    
    :param number: The number to find the last digit of.
    :return: The last digit of the number.
    """
    if number < 0:
        number = -number  # Ensure the number is positive for simplicity
    return abs(number) % 10

# Check function with provided data points
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
