def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers to find the bits that differ
    xor_result = x ^ y
    
    # Check if the result has exactly one bit set to 1
    return xor_result & (xor_result - 1) == 0

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
