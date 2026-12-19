from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the size of the binomial coefficients.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    total_sum = 0
    for k in range(n // 2 + 1):
        total_sum += comb(n, 2 * k)
    return total_sum

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
