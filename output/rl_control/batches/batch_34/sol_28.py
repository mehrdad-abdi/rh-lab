def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b  # XOR the two numbers
    return xor_result & (xor_result - 1) == 0  # Check if there's only one set bit
