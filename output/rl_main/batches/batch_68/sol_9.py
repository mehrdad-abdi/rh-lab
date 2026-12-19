def differ_At_One_Bit_Pos(a, b):
    # XOR the two numbers and count the set bits (1s)
    xor_result = a ^ b
    count = bin(xor_result).count('1')
    # Return True if there is exactly one set bit, False otherwise
    return count == 1
