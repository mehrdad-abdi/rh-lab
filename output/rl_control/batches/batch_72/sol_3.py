def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.

    :param x: First number
    :param y: Second number
    :return: True if they differ at exactly one bit position, False otherwise
    """
    # XOR the two numbers to find the positions where they differ
    xor_result = x ^ y
    # Check if the result has exactly one bit set to 1
    return xor_result & (xor_result - 1) == 0
