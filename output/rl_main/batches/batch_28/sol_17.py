def differ_At_One_Bit_Pos(num1, num2):
    x = num1 ^ num2
    count = 0
    while x:
        if x & 1:
            count += 1
        x >>= 1
    return count == 1
