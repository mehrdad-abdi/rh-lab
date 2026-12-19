def differ_At_One_Bit_Pos(a, b):
    # XORing two numbers will result in a number with bits set to 1 only at positions where the bits of the input numbers differ
    xor_result = a ^ b
    # Counting the number of set bits (1s) in the XOR result will give us the number of differing bits
    count = bin(xor_result).count('1')
    # If there is only one differing bit, the count will be 1
    return count == 1
