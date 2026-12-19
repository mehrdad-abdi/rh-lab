def decimal_to_binary(decimal):
    """
    Converts a given decimal number to its binary equivalent as a string.

    Args:
    decimal (int): The decimal number to convert.

    Returns:
    str: The binary equivalent of the decimal number as a string without leading zeros.
    """
    if decimal == 0:
        return '0'
    binary = ''
    while decimal > 0:
        remainder = decimal % 2
        binary = str(remainder) + binary
        decimal = decimal // 2
    return binary
