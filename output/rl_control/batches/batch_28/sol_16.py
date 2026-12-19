def differ_At_One_Bit_Pos(a, b):
    # XOR the two numbers to get a number with bits set at positions where a and b differ
    xor_result = a ^ b
    
    # Count the number of set bits (1s) in the xor result
    count = bin(xor_result).count('1')
    
    # If the count is exactly 1, return True, else return False
    return count == 1
