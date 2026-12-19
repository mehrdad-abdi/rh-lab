def last_Digit(number):
    """
    This function takes an integer as input and returns the last digit of the number.
    
    Args:
    number (int): The integer from which to extract the last digit.
    
    Returns:
    int: The last digit of the input number.
    """
    return abs(number) % 10
