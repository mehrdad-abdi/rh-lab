import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer
    
    Returns:
    int: The sum of even index binomial coefficients
    """
    # Calculate the sum of even index binomial coefficients
    sum_even_coeffs = 0
    for k in range(n + 1):
        binom_coeff = math.comb(n, k)
        if k % 2 == 0:
            sum_even_coeffs += binom_coeff
    return sum_even_coeffs

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
