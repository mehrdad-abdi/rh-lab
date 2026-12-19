def decimal_to_binary(decimal):
    """
    Converts a decimal number to its binary equivalent as a string without leading zeros.
    
    :param decimal: The decimal number to convert.
    :return: The binary equivalent as a string.
    """
    if decimal == 0:
        return '0'
    binary = ''
    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal = decimal // 2
    return binary
