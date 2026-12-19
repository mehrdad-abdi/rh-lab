def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = 2 * bell[i - 1]
        for j in range(i - 1, 0, -1):
            bell[i] += bell[j - 1]
    return bell[n]
