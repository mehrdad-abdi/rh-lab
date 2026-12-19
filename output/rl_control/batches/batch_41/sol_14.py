from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            sum_even += comb(n, i)
    return sum_even
