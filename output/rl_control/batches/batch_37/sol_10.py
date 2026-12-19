def decimal_to_binary(decimal_number):
    """
    Convert a given decimal number to its binary equivalent as a string.

    :param decimal_number: The decimal number to convert.
    :return: The binary equivalent as a string without leading zeros.
    """
    if decimal_number == 0:
        return '0'
    binary_number = ''
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary_number = str(remainder) + binary_number
        decimal_number = decimal_number // 2
    return binary_number
