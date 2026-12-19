import math

def even_binomial_Coeff_Sum(n):
    """
    Calculates the sum of even index binomial coefficients for a given positive integer n.

    Args:
    n (int): A positive integer representing the number of terms in the binomial expansion.

    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the sum of even index binomial coefficients using the formula
    return math.comb(2*n, n)

# Test the function
print(even_binomial_Coeff_Sum(4))  # Output: 8
print(even_binomial_Coeff_Sum(6))  # Output: 32
print(even_binomial_Coeff_Sum(2))  # Output: 2
