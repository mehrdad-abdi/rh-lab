def decimal_to_binary(decimal):
    """
    Convert a decimal number to its binary equivalent as a string.
    
    Parameters:
    decimal (int): The decimal number to convert.
    
    Returns:
    str: The binary equivalent of the decimal number.
    """
    if decimal == 0:
        return "0"
    binary = ""
    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal = decimal // 2
    return binary
