import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.

    Args:
    n (int): A positive integer

    Returns:
    int: The sum of even index binomial coefficients
    """
    # The sum of even index binomial coefficients for a number n
    # is equal to 2^(n-1)
    return 2**(n-1)
