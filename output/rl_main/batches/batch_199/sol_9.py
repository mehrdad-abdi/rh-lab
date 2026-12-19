def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    count = 0
    while xor_result:
        if xor_result & 1:
            count += 1
        xor_result >>= 1
    return count == 1
