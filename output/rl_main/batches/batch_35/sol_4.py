from math import comb

def even_binomial_Coeff_Sum(n):
    sum = 0
    for i in range(0, n + 1, 2):
        sum += comb(n, i)
    return sum
