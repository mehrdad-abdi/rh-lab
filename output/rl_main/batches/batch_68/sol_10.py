def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b
    count_one_bits = 0
    while xor_result:
        count_one_bits += xor_result & 1
        xor_result >>= 1
    return count_one_bits == 1
