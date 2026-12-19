from math import comb

def even_binomial_Coeff_Sum(n):
    result = 0
    for i in range(0, n + 1, 2):
        result += comb(n, i)
    return result
