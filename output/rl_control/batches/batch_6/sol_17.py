def differ_At_One_Bit_Pos(a, b):
    return (a ^ b).bit_count() == 1
