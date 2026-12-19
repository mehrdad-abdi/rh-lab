def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param num1: First number
    :param num2: Second number
    :return: True if the numbers differ at exactly one bit position, False otherwise
    """
    xor_result = num1 ^ num2
    return xor_result.bit_count() == 1

# Check function with provided data points
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
