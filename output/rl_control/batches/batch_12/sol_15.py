def bell_number(n):
    b = [0] * (n + 1)
    b[0], b[1] = 1, 1
    for i in range(2, n + 1):
        b[i] = b[i - 1] * i + sum(b[:i])
    return b[n]
