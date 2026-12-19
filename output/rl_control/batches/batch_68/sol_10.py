def differ_At_One_Bit_Pos(x, y):
    xor_result = x ^ y
    return xor_result.bit_count() == 1
