def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.

    :param decimal: An integer representing the decimal number to be converted.
    :return: A string representing the binary equivalent of the input decimal number.
    """
    return bin(decimal).replace("0b", "")
