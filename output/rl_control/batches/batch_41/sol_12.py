from math import comb

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using a mathematical formula
    # The sum of even index binomial coefficients in the binomial expansion of (1+1)^n is given by 2^(n-1)
    return 2**(n-1)
