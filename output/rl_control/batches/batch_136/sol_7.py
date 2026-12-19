def bell_number(n):
    if n == 0:
        return 1
    b = [0] * (n + 1)
    b[0] = 1
    for i in range(1, n + 1):
        b[i] = sum(b[j - 1] for j in range(1, i + 1))
    return b[n]
