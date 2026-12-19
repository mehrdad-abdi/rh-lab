from math import factorial

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for the sum of even indexed coefficients
    return factorial(n) // (factorial(n // 2) * factorial(n // 2))
