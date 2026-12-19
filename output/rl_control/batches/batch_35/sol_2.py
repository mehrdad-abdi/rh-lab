import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using the formula
    # C(n, 0) + C(n, 2) + C(n, 4) + ... + C(n, n)
    total_sum = math.pow(2, n // 2)
    return total_sum
