def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers
    xor_result = x ^ y
    # Count the number of set bits in the XOR result
    count_set_bits = bin(xor_result).count('1')
    # If the count is exactly 1, the numbers differ at one bit position
    return count_set_bits == 1
