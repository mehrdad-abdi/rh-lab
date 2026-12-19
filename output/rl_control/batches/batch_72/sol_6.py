def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers to find the positions where they differ
    xor_result = x ^ y
    # Check if the result has exactly one bit set
    return xor_result & (xor_result - 1) == 0
