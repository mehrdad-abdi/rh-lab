def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param num1: First number to compare.
    :param num2: Second number to compare.
    :return: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to find the bits that are different
    xor_result = num1 ^ num2
    # Count the number of set bits (1s) in the XOR result
    count_set_bits = bin(xor_result).count('1')
    # If there is exactly one set bit, the numbers differ at one bit position
    return count_set_bits == 1

# Check function with provided data points
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
