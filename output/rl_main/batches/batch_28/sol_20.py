def differ_At_One_Bit_Pos(n1, n2):
    diff = n1 ^ n2  # XOR operation to get the bits that are different
    count = 0
    while diff:
        count += diff & 1  # Increment count if the least significant bit is 1
        diff >>= 1  # Right shift to check the next bit
    return count == 1  # Return True if exactly one bit is different, False otherwise
