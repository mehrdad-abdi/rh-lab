def decimal_to_binary(decimal):
    """
    Convert a given decimal number to its binary equivalent as a string.
    
    :param decimal: The decimal number to convert.
    :return: A string representing the binary equivalent of the decimal number.
    """
    return bin(decimal).replace("0b", "")
