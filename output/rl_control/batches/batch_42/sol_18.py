def differ_At_One_Bit_Pos(n1, n2):
    """
    Check if two numbers differ at one bit position only.

    :param n1: First number
    :param n2: Second number
    :return: True if the numbers differ at one bit position only, False otherwise
    """
    # XOR the numbers
    xor_result = n1 ^ n2
    
    # Count the set bits in the XOR result
    set_bits_count = bin(xor_result).count('1')
    
    # Return True if there is exactly one set bit, False otherwise
    return set_bits_count == 1
