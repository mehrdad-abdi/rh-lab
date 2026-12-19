def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to get a number with bits set at positions where num1 and num2 differ
    xor_result = num1 ^ num2
    # Count the number of set bits (1s) in the XOR result
    count = bin(xor_result).count('1')
    # Return True if there's exactly one set bit, otherwise False
    return count == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
