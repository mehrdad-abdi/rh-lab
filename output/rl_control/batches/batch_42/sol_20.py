def differ_At_One_Bit_Pos(x, y):
    xor_result = x ^ y
    count_one = 0
    while xor_result:
        count_one += xor_result & 1
        xor_result >>= 1
    return count_one == 1
