def differ_At_One_Bit_Pos(x, y):
    xor = x ^ y
    return xor & (xor + 1) == 0
