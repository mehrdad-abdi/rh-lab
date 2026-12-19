import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients in a given integer n.
    
    :param n: A positive integer.
    :return: The sum of even index binomial coefficients.
    """
    # Calculate the number of ways to choose k elements out of n
    def binomial_coefficient(n, k):
        return math.comb(n, k)
    
    # Calculate the sum of even index binomial coefficients
    sum_even = 0
    for k in range(1, n + 1, 2):
        sum_even += binomial_coefficient(n, k)
    
    return sum_even

# Test the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
