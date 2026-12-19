def bell_number(n):
    if n == 0:
        return 1
    bell = [1] * (n + 1)
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] * bell[i - j - 1] for j in range(i))
    return bell[n]
