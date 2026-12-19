def differ_At_One_Bit_Pos(n1, n2):
    """
    Check whether the two numbers differ at one bit position only.
    
    Args:
    n1 (int): First number.
    n2 (int): Second number.
    
    Returns:
    bool: True if the numbers differ at one bit position, False otherwise.
    """
    return n1 ^ n2 == 1

# Test cases
assert differ_At_One_Bit_Pos(13,9) == True
assert differ_At_One_Bit_Pos(15,8) == False
assert differ_At_One_Bit_Pos(2,4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
