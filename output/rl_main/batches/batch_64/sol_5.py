import math

def even_binomial_Coeff_Sum(n):
    total = 0
    for k in range(n // 2 + 1):
        total += math.comb(n, 2 * k)
    return total
