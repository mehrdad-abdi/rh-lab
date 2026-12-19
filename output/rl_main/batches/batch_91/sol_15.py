def differ_At_One_Bit_Pos(a, b):
    count = 0
    while a > 0 or b > 0:
        if a % 2 != b % 2:
            count += 1
        a //= 2
        b //= 2
    return count == 1
