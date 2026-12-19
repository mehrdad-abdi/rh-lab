def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    # Count the number of set bits (1s) in the xor_result
    count = bin(xor_result).count('1')
    return count == 1
