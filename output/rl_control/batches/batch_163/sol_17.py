def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    count = 0
    while xor_result:
        count += xor_result & 1
        xor_result >>= 1
    return count == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
