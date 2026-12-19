def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    Parameters:
    num1 (int): First integer.
    num2 (int): Second integer.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to find the bits that are different
    xor_result = num1 ^ num2
    
    # Count the number of set bits in the XOR result
    bit_count = bin(xor_result).count('1')
    
    # Return True if there is exactly one set bit, False otherwise
    return bit_count == 1
