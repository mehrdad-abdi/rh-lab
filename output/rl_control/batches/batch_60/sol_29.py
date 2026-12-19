def last_Digit(number):
    """
    Find the last digit of the given number.
    
    Args:
    number (int): The number to find the last digit of.
    
    Returns:
    int: The last digit of the number.
    """
    # Return the absolute value of the number modulo 10
    return abs(number) % 10
