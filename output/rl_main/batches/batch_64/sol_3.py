import math

def even_binomial_Coeff_Sum(n):
    sum_even = 0
    for k in range(0, n + 1, 2):
        binom_coeff = math.comb(n, k)
        sum_even += binom_coeff
    return sum_even
