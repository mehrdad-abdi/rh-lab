def is_Diff(num):
    str_num = str(num)
    total = 0
    for i in range(len(str_num)):
        if i % 2 == 0:
            total += int(str_num[i])
        else:
            total -= int(str_num[i])
    return total % 11 == 0
