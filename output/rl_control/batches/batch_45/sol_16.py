def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent, represented as a string with no leading zeros.
    
    :param decimal: int - The decimal number to be converted.
    :return: str - The binary representation of the decimal number.
    """
    return bin(decimal).replace("0b", "")
