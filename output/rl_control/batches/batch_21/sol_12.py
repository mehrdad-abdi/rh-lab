import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer representing the input.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the sum using the formula: sum(2^k for k in range(0, n, 2))
    return sum(2**k for k in range(0, n, 2))

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
