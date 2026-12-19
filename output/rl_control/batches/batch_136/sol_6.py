def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] * comb(i - 1, j) for j in range(i))
    return bell[n]

from math import comb
