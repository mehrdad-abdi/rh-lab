def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find differing bits
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    count = bin(xor_result).count('1')
    # If there is exactly one set bit, they differ at one bit position
    return count == 1

# Test cases to verify the correctness of the function
assert differ_At_One_Bit_Pos(13,9) == True
assert differ_At_One_Bit_Pos(15,8) == False
assert differ_At_One_Bit_Pos(2,4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
