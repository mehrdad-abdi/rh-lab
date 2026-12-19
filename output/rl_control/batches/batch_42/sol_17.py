def differ_At_One_Bit_Pos(num1, num2):
    count = 0
    while num1 != 0 or num2 != 0:
        if num1 & 1 != num2 & 1:
            count += 1
        num1 >>= 1
        num2 >>= 1
    return count == 1
