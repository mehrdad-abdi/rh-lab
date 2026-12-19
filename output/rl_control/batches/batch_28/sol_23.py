def differ_At_One_Bit_Pos(a, b):
    """
    Check whether two numbers differ at one bit position only or not.
    
    Args:
    a (int): First number.
    b (int): Second number.
    
    Returns:
    bool: True if the numbers differ at one bit position, False otherwise.
    """
    # XOR the numbers to find the positions where they differ
    xor_result = a ^ b
    
    # Count the number of set bits in the XOR result
    count_set_bits = bin(xor_result).count('1')
    
    # If there is exactly one set bit, the numbers differ at one bit position
    return count_set_bits == 1
