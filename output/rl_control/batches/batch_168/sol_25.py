def last_Digit(number):
    """
    Returns the last digit of the given number.
    
    Examples:
    last_Digit(123) == 3
    last_Digit(25) == 5
    last_Digit(30) == 0
    """
    return abs(number) % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
