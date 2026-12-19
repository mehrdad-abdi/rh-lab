def is_Diff(n):
    total = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            total += int(str(n)[i])
        else:
            total -= int(str(n)[i])
    return total % 11 == 0
