def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string with no leading zeros.
    
    Parameters:
    decimal_number (int): The decimal number to be converted.
    
    Returns:
    str: The binary equivalent of the given decimal number as a string.
    """
    return bin(decimal_number).replace("0b", "")

# Test cases
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
