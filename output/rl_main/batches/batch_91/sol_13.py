def differ_At_One_Bit_Pos(n1, n2):
    xor_result = n1 ^ n2
    count = 0
    while xor_result > 0:
        if xor_result & 1 == 1:
            count += 1
        xor_result >>= 1
    return count == 1
