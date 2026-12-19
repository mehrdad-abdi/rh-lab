def bell_number(n):
    if n < 0:
        return "Invalid input"
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] * bell[i - 1 - j] for j in range(i))
    return bell[n]
