import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for the even index
    return math.comb(n, n//2)
