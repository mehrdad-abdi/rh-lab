def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    count_one = 0
    while xor_result:
        count_one += xor_result & 1
        xor_result >>= 1
    return count_one == 1
