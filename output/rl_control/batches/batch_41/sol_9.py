import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients in the binomial expansion of (2^n - 1).
    
    :param n: Positive integer representing the power of 2.
    :return: Sum of even index binomial coefficients.
    """
    return (1 << (n - 1)) - 1

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
