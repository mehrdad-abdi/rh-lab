def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.

    Args:
    decimal (int): The decimal number to convert.

    Returns:
    str: The binary equivalent of the decimal number.
    """
    return bin(decimal).replace("0b", "")
