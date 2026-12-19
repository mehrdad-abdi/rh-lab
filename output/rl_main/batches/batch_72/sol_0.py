def differ_At_One_Bit_Pos(num1, num2):
    xor_result = num1 ^ num2
    set_bits_count = 0
    while xor_result:
        if xor_result & 1:
            set_bits_count += 1
        xor_result >>= 1
    return set_bits_count == 1
