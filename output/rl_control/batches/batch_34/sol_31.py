def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b  # XOR operation to find the differing bits
    return xor_result & (xor_result - 1) == 0  # Check if there is only one set bit
