def differ_At_One_Bit_Pos(num1, num2):
    diff_count = 0
    while num1 or num2:
        if num1 % 2 != num2 % 2:
            diff_count += 1
        num1 //= 2
        num2 //= 2
    return diff_count == 1
