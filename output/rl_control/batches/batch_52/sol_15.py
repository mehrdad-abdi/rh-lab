def decimal_to_binary(decimal):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.

    :param decimal: Integer, the decimal number to convert.
    :return: String, the binary equivalent of the decimal number.
    """
    if decimal == 0:
        return "0"
    binary = ""
    while decimal > 0:
        remainder = decimal % 2
        binary = str(remainder) + binary
        decimal //= 2
    return binary
