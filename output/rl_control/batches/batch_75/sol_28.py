def last_Digit(number):
    """
    Returns the last digit of a given number.

    :param number: The number to find the last digit of.
    :return: The last digit of the number.
    """
    # Ensure the number is positive
    number = abs(number)
    
    # Extract the last digit
    last_digit = number % 10
    
    return last_digit
