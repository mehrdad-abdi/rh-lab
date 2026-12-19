from math import comb

def bell_number(n):
    if n == 0:
        return 1
    result = 0
    for k in range(n + 1):
        result += comb(n, k) * bell_number(k)
    return result
