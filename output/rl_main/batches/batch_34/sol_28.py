def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b  # XOR the two numbers
    count_set_bits = 0
    while xor_result:
        count_set_bits += xor_result & 1  # Count the number of set bits
        xor_result >>= 1  # Right shift xor_result by 1 bit
    return count_set_bits == 1  # Return True if exactly one bit is set, False otherwise
