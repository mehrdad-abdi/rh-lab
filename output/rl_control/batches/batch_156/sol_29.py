def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to get a number with bits set at positions where the bits of num1 and num2 differ
    xor_result = num1 ^ num2
    # Check if the count of set bits in xor_result is exactly 1
    return xor_result.bit_count() == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
