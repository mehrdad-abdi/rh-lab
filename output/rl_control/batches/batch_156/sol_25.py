def differ_At_One_Bit_Pos(a, b):
    """
    Check if two numbers differ at exactly one bit position.

    Parameters:
    a (int): The first integer.
    b (int): The second integer.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    xor_result = a ^ b
    return xor_result & (xor_result - 1) == 0

# Check function with provided data points
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
