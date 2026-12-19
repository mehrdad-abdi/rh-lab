def differ_At_One_Bit_Pos(num1, num2):
    # XOR the numbers to find the differing bits
    xor_result = num1 ^ num2
    
    # Check if the result has only one bit set (one differing bit)
    if xor_result & (xor_result - 1) == 0:
        return True
    else:
        return False
