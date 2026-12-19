import math

def even_binomial_Coeff_Sum(n):
    result = 0
    for i in range(n + 1):
        if i % 2 == 0:
            result += math.comb(n, i)
    return result
