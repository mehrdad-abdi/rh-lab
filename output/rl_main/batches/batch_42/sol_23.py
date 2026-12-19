def differ_At_One_Bit_Pos(x, y):
    # XOR the two numbers to get a number with bits set at positions where x and y differ
    xor_result = x ^ y
    
    # Count the number of set bits in the XOR result
    count = 0
    while xor_result > 0:
        count += xor_result & 1  # Add 1 if the least significant bit is set
        xor_result >>= 1  # Right shift to check the next bit
    
    # If there is exactly one set bit, the numbers differ at one bit position
    return count == 1
