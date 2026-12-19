import math

def even_binomial_Coeff_Sum(n):
    if n % 2 != 0:
        return 0
    return 2 ** (n // 2)
