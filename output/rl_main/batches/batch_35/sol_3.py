import math

def even_binomial_Coeff_Sum(n):
    total = 0
    for k in range(0, n+1, 2):
        total += math.comb(n, k)
    return total
