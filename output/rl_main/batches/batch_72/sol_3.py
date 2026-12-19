def differ_At_One_Bit_Pos(x, y):
    diff = x ^ y
    return bin(diff).count('1') == 1
