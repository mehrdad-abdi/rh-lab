def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers and count the number of set bits
    xor_result = num1 ^ num2
    count = bin(xor_result).count('1')
    # Return True if there is exactly one set bit, otherwise False
    return count == 1
