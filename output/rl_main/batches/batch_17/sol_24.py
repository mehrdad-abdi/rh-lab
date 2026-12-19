from math import comb

def even_binomial_Coeff_Sum(n):
    return sum(comb(n, i) for i in range(0, n+1, 2))
