import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(0, n + 1, 2):
        coefficient = math.comb(n, i)
        total_sum += coefficient
    return total_sum
