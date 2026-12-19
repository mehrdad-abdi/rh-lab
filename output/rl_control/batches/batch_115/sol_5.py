def decimal_to_binary(number):
    """
    Convert a given decimal number to its binary equivalent as a string without leading zeros.
    
    :param number: An integer representing the decimal number to convert.
    :return: A string representing the binary equivalent of the given decimal number.
    """
    return bin(number).replace("0b", "")

# Check function with provided data points
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
