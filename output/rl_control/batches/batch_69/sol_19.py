def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent represented as a string with no leading zeros.

    Args:
    number (int): The decimal number to convert.

    Returns:
    str: The binary representation of the given decimal number.
    """
    if number == 0:
        return '0'
    binary_representation = ''
    while number > 0:
        binary_representation = str(number % 2) + binary_representation
        number = number // 2
    return binary_representation
