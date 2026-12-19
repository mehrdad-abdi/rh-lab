def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b  # Perform XOR operation to get a number with bits set where a and b differ
    count = 0  # Counter to count the number of set bits in xor_result
    while xor_result:
        count += xor_result & 1  # Increment count if the least significant bit is set
        xor_result >>= 1  # Right shift xor_result to check the next bit
    return count == 1  # Return True if there's exactly one set bit, False otherwise
