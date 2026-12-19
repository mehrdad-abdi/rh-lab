def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    Args:
    number (int): The decimal number to convert.
    
    Returns:
    str: The binary representation of the decimal number, as a string.
    """
    return bin(number).replace("0b", "")
