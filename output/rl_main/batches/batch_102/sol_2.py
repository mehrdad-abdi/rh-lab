def is_Diff(n):
    s = str(n)
    total = 0
    for i, digit in enumerate(s):
        if i % 2 == 0:
            total += int(digit)
        else:
            total -= int(digit)
    return total % 11 == 0
