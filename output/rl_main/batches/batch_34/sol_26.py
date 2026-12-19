def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find the differing bits
    xor_result = num1 ^ num2
    
    # Count the number of set bits in the XOR result
    count = 0
    while xor_result:
        count += xor_result & 1
        xor_result >>= 1
    
    # If there is exactly one set bit, the numbers differ at one bit position
    return count == 1
