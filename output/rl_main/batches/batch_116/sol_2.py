import math

def even_binomial_Coeff_Sum(n):
    sum_even = 0
    for i in range(0, n+1, 2):
        bin_coeff = math.comb(n, i)
        sum_even += bin_coeff
    return sum_even
