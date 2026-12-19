import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms in the binomial expansion.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Using the property that the sum of binomial coefficients at even indices equals 2^(n-1)
    return 2**(n-1)
