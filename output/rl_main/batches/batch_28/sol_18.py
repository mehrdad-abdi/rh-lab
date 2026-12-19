def differ_At_One_Bit_Pos(a, b):
    # XOR the two numbers to find the differing bits
    xor_result = a ^ b
    
    # Check if the result has exactly one set bit (since 1^0=1, 0^1=1, and 0^0=0)
    return xor_result & (xor_result - 1) == 0
