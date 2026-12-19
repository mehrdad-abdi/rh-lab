def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    x (int): First number
    y (int): Second number

    Returns:
    bool: True if the numbers differ at one bit position, False otherwise.
    """
    xor_result = x ^ y  # XOR of x and y gives a number with bits set where x and y differ
    return xor_result & (xor_result - 1) == 0  # Check if there is only one bit set in xor_result

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
