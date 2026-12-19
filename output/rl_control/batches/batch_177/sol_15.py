def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.

    Args:
    number (int): The decimal number to convert.

    Returns:
    str: The binary representation of the decimal number as a string.
    """
    return bin(number).replace("0b", "")

# Test cases
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
