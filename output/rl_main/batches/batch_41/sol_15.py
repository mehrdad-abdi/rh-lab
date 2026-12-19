import math

def even_binomial_Coeff_Sum(n):
    if n < 0:
        return "Input must be a positive integer."
    sum_even = 0
    for i in range(0, n + 1, 2):
        sum_even += math.comb(n, i)
    return sum_even
