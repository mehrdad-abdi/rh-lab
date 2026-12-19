def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find the differing bits
    xor_result = num1 ^ num2
    # Count the number of bits that are set to 1 in the XOR result
    count = bin(xor_result).count('1')
    # If there's exactly one bit set to 1, return True, else False
    return count == 1
