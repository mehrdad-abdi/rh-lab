import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(n + 1):
        binom_coeff = math.comb(n, i)
        if i % 2 == 0:
            total_sum += binom_coeff
    return total_sum
