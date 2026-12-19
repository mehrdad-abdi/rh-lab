import math

def even_binomial_Coeff_Sum(n):
    even_sum = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            even_sum += math.comb(n, i)
    return even_sum
