def decimal_to_binary(n):
    """
    Convert a decimal number to its binary equivalent as a string with no leading zeros.
    
    :param n: Decimal number to convert
    :return: Binary representation as a string
    """
    return bin(n).replace("0b", "")
