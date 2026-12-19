def last_Digit(number):
    """
    Finds the last digit of a given number.
    
    Parameters:
    - number: An integer whose last digit is to be found.
    
    Returns:
    - An integer representing the last digit of the given number.
    """
    return abs(number) % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
