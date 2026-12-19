def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    # Check if the number of set bits in xor_result is 1
    return xor_result.bit_count() == 1
