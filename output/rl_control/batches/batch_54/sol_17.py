def is_Diff(n):
    str_n = str(n)
    if len(str_n) % 2 == 1:
        return False
    total = 0
    for i in range(len(str_n) // 2):
        total += int(str_n[i]) - int(str_n[len(str_n) - i - 1])
    return total % 11 == 0
