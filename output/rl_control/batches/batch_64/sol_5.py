import math

def even_binomial_Coeff_Sum(n):
    """
    Calculates the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms in the binomial expansion.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # The sum of even index binomial coefficients in the expansion of (1 + 1)^n is equal to
    # 2^(n-1). This is a known property of binomial coefficients.
    return 2 ** (n - 1)

# Test cases to verify the correctness of the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
