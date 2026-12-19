import math

def even_binomial_Coeff_Sum(n):
    result = 1
    for i in range(1, n+1):
        result *= (2*i) / (i+1)
    return int(result)
