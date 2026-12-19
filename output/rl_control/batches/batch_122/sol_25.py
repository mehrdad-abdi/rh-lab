def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.

    Parameters:
    num1 (int): First number.
    num2 (int): Second number.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    xor_result = num1 ^ num2
    count_set_bits = bin(xor_result).count('1')
    return count_set_bits == 1

# Check function with provided data points
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
