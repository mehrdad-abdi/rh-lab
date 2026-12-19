def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b  # XOR operation to get the bits that differ
    count = 0
    while xor_result > 0:
        count += xor_result & 1  # Count the bits set to 1 in the xor_result
        xor_result >>= 1  # Right shift xor_result to check the next bit
    return count == 1  # If count is 1, there is exactly one bit difference
