from math import factorial

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms in the sequence.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the sum of even index binomial coefficients
    even_sum = 2 ** ((n - 1) // 2)
    return even_sum

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
