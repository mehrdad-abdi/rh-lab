def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    :param num1: First number to compare.
    :param num2: Second number to compare.
    :return: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to get a number that has only bits set where num1 and num2 differ
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    count_set_bits = bin(xor_result).count('1')
    # If there's exactly one set bit, the numbers differ at one bit position
    return count_set_bits == 1

# Test cases to verify the correctness of the function
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
