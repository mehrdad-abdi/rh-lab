def is_Diff(n):
    s = str(n)
    num = 0
    for i in range(len(s)):
        num += int(s[i]) * (2 if i % 2 == 1 else 1)
    return num % 11 == 0
