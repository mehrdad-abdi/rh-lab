def last_Digit(number):
    """
    Finds the last digit of a given number.
    
    Parameters:
    number (int): The number to find the last digit of.
    
    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function with provided data points
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
