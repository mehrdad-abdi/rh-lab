from math import comb

def bell_number(n):
    bell = [0] * (n+1)
    bell[0] = 1
    for i in range(1, n+1):
        bell[i] = sum(comb(i, k) * bell[k] for k in range(i+1))
    return bell[n]
