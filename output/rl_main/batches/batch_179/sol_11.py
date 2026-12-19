def is_Diff(n):
    total = 0
    for i in range(len(str(n))):
        digit = int(str(n)[i])
        if i % 2 == 0:
            total += digit
        else:
            total -= digit
    return total % 11 == 0
