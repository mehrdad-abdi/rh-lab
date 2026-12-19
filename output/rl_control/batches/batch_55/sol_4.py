def differ_At_One_Bit_Pos(x, y):
    """
    Determine if two integers differ at exactly one bit position.
    
    Args:
    x (int): First integer to compare.
    y (int): Second integer to compare.
    
    Returns:
    bool: True if x and y differ at exactly one bit position, False otherwise.
    """
    xor_result = x ^ y
    return xor_result & (xor_result - 1) == 0

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
