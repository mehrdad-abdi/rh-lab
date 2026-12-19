def bell_number(n):
    if n == 0:
        return 1
    b = [0] * (n+1)
    b[0] = 1
    for i in range(1, n+1):
        b[i] = sum(b[j] * math.comb(i-1, j) for j in range(i))
    return b[n]
