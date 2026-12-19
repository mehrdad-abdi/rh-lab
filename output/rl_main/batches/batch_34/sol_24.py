def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers to get a number with bits set at positions where x and y differ
    xor_result = x ^ y
    # Count the number of set bits in the xor_result
    count = bin(xor_result).count('1')
    # If there is only one set bit, the numbers differ at one bit position
    return count == 1
