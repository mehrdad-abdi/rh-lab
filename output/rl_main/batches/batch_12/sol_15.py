def bell_number(n):
    b = [0] * (n + 1)
    b[0] = 1
    for i in range(1, n + 1):
        b[i] = sum(b[j - 1] for j in range(i))
    return b[n]
