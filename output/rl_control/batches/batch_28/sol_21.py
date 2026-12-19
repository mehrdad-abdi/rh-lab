def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    num1 (int): First number
    num2 (int): Second number

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR operation to get a number with bits set where num1 and num2 differ
    xor_result = num1 ^ num2
    
    # Check if the result of XOR is exactly one bit
    return xor_result & (xor_result - 1) == 0
