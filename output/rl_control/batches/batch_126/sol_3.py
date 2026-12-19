def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    Parameters:
    number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the given decimal number.
    """
    if number == 0:
        return '0'
    binary_str = ''
    while number > 0:
        binary_str = str(number % 2) + binary_str
        number = number // 2
    return binary_str

# Check function with provided data points
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
