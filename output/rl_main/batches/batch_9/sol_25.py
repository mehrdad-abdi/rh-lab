import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    # Using the formula: sum_even_binomial_coeff = 2^(n/2) * (2^(n/2) - 1) / 3
    sum_even_binomial_coeff = int((2**(n/2)) * ((2**(n/2)) - 1) / 3)
    return sum_even_binomial_coeff
