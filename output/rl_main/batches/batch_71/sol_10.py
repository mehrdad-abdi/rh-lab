from math import comb

def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += comb(i - 1, j) * bell[j]
    return bell[n]
