def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    return bin(xor_result).count('1') == 1
