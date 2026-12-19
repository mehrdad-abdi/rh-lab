def differ_At_One_Bit_Pos(num1, num2):
    # XOR of num1 and num2 will have all differing bits
    xor_result = num1 ^ num2
    # Check if there is exactly one bit set
    return xor_result & (xor_result - 1) == 0
