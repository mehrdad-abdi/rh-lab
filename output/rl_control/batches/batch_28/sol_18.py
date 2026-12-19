def differ_At_One_Bit_Pos(a, b):
    # XOR the two numbers to find the differing bits
    xor_result = a ^ b
    
    # Check if the result is greater than 1, but not a power of 2
    if xor_result > 1 and not (xor_result & (xor_result - 1)):
        return True
    else:
        return False
