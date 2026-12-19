def differ_At_One_Bit_Pos(x, y):
    return bin(x ^ y)[2:].count('1') == 1
