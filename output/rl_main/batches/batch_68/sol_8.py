def differ_At_One_Bit_Pos(n1, n2):
    return (n1 ^ n2) & ((n1 ^ n2) - 1) == 0
