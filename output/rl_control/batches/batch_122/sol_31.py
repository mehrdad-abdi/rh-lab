def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find the positions where they differ
    xor_result = num1 ^ num2
    # Check if the result is a single 1 (which means they differ at one bit position)
    return xor_result & (xor_result - 1) == 0

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
