def bell_number(n):
    if n < 2:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] for j in range(i))
    return bell[n]
