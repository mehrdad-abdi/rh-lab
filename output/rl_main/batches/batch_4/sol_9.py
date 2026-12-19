def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] * comb(i, j - 1) for j in range(1, i + 1))
    return bell[n]
