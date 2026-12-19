def differ_At_One_Bit_Pos(num1, num2):
    # XOR operation compares each bit of num1 and num2
    xor_result = num1 ^ num2
    
    # If the XOR result is zero, the two numbers are the same
    # If the XOR result has only one bit set to 1, it means the two numbers differ at exactly one bit position
    return xor_result.bit_count() == 1
