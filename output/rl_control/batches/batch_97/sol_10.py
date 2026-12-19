import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the order of the binomial coefficients.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even = 0
    for k in range(n + 1):
        if k % 2 == 0:
            binom_coeff = math.comb(n, k)
            sum_even += binom_coeff
    return sum_even

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
