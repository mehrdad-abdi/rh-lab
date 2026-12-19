def differ_At_One_Bit_Pos(a, b):
    # Perform XOR operation between a and b
    xor_result = a ^ b
    
    # Check if the result has only one bit set
    return xor_result & (xor_result - 1) == 0
