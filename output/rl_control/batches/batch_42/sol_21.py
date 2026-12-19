def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    return xor_result.bit_count() == 1
