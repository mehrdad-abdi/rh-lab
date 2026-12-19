def is_Diff(num):
    total = 0
    length = len(str(num))
    for i in range(length):
        if i % 2 == 0:
            total += int(str(num)[i])
        else:
            total -= int(str(num)[i])
    return total % 11 == 0
