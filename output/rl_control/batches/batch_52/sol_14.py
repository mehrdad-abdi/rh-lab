def decimal_to_binary(n):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.
    
    :param n: Integer representing the decimal number
    :return: String representing the binary equivalent of the decimal number
    """
    return bin(n).replace("0b", "")
