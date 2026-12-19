import math

def catalan_number(n):
    if n == 0:
        return 1
    catalan = 0
    for i in range(n):
        catalan += math.comb(n, i) * catalan_number(i)
    return catalan
