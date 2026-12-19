import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    return math.comb(2*n, n) // (2**(n//2))
