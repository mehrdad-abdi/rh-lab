def decimal_to_binary(decimal_number):
    """
    Convert a decimal number to its binary equivalent as a string.
    
    Args:
    decimal_number (int): The decimal number to be converted.
    
    Returns:
    str: The binary equivalent of the given decimal number as a string.
    """
    if decimal_number == 0:
        return '0'
    binary_digits = []
    while decimal_number > 0:
        binary_digits.append(str(decimal_number % 2))
        decimal_number //= 2
    binary_digits.reverse()
    return ''.join(binary_digits)
