def differ_At_One_Bit_Pos(num1, num2):
    count = 0
    while num1 > 0 and num2 > 0:
        if num1 & 1 != num2 & 1:
            count += 1
        num1 >>= 1
        num2 >>= 1
    if num1 > 0 or num2 > 0:
        count += 1
    return count == 1

# Test cases
assert differ_At_One_Bit_Pos(13, 9) == True
assert differ_At_One_Bit_Pos(15, 8) == False
assert differ_At_One_Bit_Pos(2, 4) == False
assert differ_At_One_Bit_Pos(2, 3) == True
assert differ_At_One_Bit_Pos(5, 1) == True
assert differ_At_One_Bit_Pos(1, 5) == True
