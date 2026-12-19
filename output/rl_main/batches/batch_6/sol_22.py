def differ_At_One_Bit_Pos(a, b):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param a: First number
    :param b: Second number
    :return: True if the numbers differ at exactly one bit position, False otherwise
    """
    # XOR the two numbers
    xor_result = a ^ b
    # Check if the result is a power of two (only one bit is set)
    return xor_result & (xor_result - 1) == 0
