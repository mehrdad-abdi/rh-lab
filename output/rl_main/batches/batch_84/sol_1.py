import math

def even_binomial_Coeff_Sum(n):
    sum_even = 0
    for i in range(n + 1):
        if i % 2 == 0:
            sum_even += math.comb(n, i)
    return sum_even
