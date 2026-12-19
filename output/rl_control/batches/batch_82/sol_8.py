def last_Digit(number):
    """
    Find the last digit of the given number.

    Args:
    number (int): The number from which to find the last digit.

    Returns:
    int: The last digit of the number.
    """
    # Ensure the number is positive for simplicity
    if number < 0:
        number = -number
    
    # Return the last digit by taking the modulus of 10
    return number % 10
