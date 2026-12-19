def differ_At_One_Bit_Pos(x, y):
    xor_result = x ^ y  # XOR operation to find differing bits
    return xor_result.count(1) == 1  # Check if there's only one bit different
