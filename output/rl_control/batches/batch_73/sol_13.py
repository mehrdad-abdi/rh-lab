def decimal_to_binary(decimal_number):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.
    
    Args:
    decimal_number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the decimal number as a string.
    """
    # Convert the decimal number to binary and return the string representation
    return bin(decimal_number).replace("0b", "")
