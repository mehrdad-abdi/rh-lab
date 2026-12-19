def last_Digit(number):
    """
    Return the last digit of the given number.
    
    Args:
    number (int): The number from which to extract the last digit.
    
    Returns:
    int: The last digit of the number.
    """
    if number < 0:
        number = -number  # Make the number positive if it's negative
    return number % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
