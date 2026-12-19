def decimal_to_binary(decimal):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.
    
    Args:
    decimal (int): The decimal number to convert.
    
    Returns:
    str: The binary representation of the decimal number as a string.
    """
    return bin(decimal).replace("0b", "")
