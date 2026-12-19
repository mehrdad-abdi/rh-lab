def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to find the bits that are different
    xor_result = num1 ^ num2
    # Count the number of bits that are different
    count = 0
    while xor_result > 0:
        count += xor_result & 1  # Increment count if the least significant bit is 1
        xor_result >>= 1  # Right shift to check the next bit
    # If the count is 1, the numbers differ at one bit position
    return count == 1
