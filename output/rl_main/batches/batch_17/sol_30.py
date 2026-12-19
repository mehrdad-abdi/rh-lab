import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    return math.factorial(2*n) // (2**(n+1))
