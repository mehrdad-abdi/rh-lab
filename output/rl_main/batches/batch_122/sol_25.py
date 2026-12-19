def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b
    count = 0
    while xor_result > 0:
        count += xor_result & 1
        xor_result >>= 1
    return count == 1
