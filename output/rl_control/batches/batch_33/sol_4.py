def bell_number(n):
    if n <= 0:
        return 0
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] * comb(i - 1, j) for j in range(1, i + 1))
    return bell[n]
