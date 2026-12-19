def differ_At_One_Bit_Pos(num1, num2):
    # XOR operation to find differing bits
    xor_result = num1 ^ num2
    # Count the number of bits set to 1 in the XOR result
    count = bin(xor_result).count('1')
    return count == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
