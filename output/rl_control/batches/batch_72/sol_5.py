def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    num1 (int): First number.
    num2 (int): Second number.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers
    xor_result = num1 ^ num2
    
    # Check if the result has only one bit set
    return xor_result & (xor_result - 1) == 0

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
