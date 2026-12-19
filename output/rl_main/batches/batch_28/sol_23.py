def differ_At_One_Bit_Pos(a, b):
    # XOR the two numbers to find the bits that differ
    xor_result = a ^ b
    # Count the number of 1s in the XOR result
    count = bin(xor_result).count('1')
    # If the count is 1, the numbers differ at one bit position
    return count == 1
