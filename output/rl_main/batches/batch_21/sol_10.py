import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for k in range(n // 2 + 1):
        total_sum += math.comb(n, k) * 2 ** k
    return total_sum
