def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers to find positions where they differ
    xor_result = x ^ y
    # Count the number of set bits in the XOR result
    count = bin(xor_result).count('1')
    # Return True if there is exactly one set bit, otherwise False
    return count == 1
