def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find the positions where they differ
    xor_result = num1 ^ num2
    # Count the number of set bits in the result
    count_set_bits = bin(xor_result).count('1')
    # If there is exactly one set bit, the numbers differ at one bit position
    return count_set_bits == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
