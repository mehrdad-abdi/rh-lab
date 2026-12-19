def last_Digit(number):
    """
    This function takes an integer and returns the last digit of that integer.
    
    Args:
    number (int): The number from which to extract the last digit.
    
    Returns:
    int: The last digit of the given number.
    """
    return abs(number) % 10

# Check function with provided data points
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
