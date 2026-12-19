def differ_At_One_Bit_Pos(x, y):
    x ^= y
    count = 0
    while x:
        count += x & 1
        x >>= 1
    return count == 1
