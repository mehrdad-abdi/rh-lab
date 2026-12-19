def bell_number(n):
    if n == 0:
        return 1
    elif n == 1:
        return 1
    else:
        bell = [1] * (n + 1)
        for i in range(2, n + 1):
            bell[i] = sum(bell[j - 1] for j in range(i))
        return bell[n]
