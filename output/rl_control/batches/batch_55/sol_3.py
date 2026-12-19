def differ_At_One_Bit_Pos(num1, num2):
    # XORing the two numbers will result in a number with bits set where the corresponding bits of num1 and num2 differ
    xor_result = num1 ^ num2
    
    # If the result has exactly one bit set, then the numbers differ at one bit position
    return xor_result.bit_count() == 1
