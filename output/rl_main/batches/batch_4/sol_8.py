def bell_number(n):
    if n <= 1:
        return 1
    b = [0] * (n + 1)
    b[0], b[1] = 1, 1
    for i in range(2, n + 1):
        b[i] = sum(b[j] for j in range(0, i))
    return b[n]
