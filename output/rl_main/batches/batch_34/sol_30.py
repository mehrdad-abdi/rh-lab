def differ_At_One_Bit_Pos(num1, num2):
    diff = num1 ^ num2
    return bin(diff).count('1') == 1
