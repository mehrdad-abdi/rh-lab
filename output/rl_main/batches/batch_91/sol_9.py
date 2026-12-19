def differ_At_One_Bit_Pos(num1, num2):
    count = 0
    while num1 > 0 or num2 > 0:
        if num1 % 2 != num2 % 2:
            count += 1
        if count > 1:
            return False
        num1 = num1 // 2
        num2 = num2 // 2
    return count == 1
