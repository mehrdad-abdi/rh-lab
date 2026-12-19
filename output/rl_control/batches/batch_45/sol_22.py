def decimal_to_binary(number):
    """
    Converts a given decimal number to its binary equivalent as a string with no leading zeros.
    
    Args:
    number (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the given decimal number as a string with no leading zeros.
    """
    return bin(number).replace("0b", "")
