def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent, represented as a string with no leading zeros.
    
    Args:
    decimal (int): The decimal number to convert.
    
    Returns:
    str: The binary representation of the decimal number as a string.
    """
    return bin(decimal).replace("0b", "")

# Check function with provided data points
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
