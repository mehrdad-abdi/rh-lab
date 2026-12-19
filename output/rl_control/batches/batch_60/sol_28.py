def last_Digit(num):
    """
    Return the last digit of the given number.
    
    Examples:
    last_Digit(123) == 3
    last_Digit(25) == 5
    last_Digit(30) == 0
    """
    return abs(num) % 10
