import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.

    Args:
    n (int): A positive integer.

    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the binomial coefficient using the formula C(n, k) = n! / (k! * (n-k)!)
    # Sum the coefficients at even indices by considering the binomial expansion of (1+1)^n
    # and taking the sum of the coefficients at even powers of 2
    # The sum of even index binomial coefficients is 2^(n-1)
    return 2 ** (n - 1)

# Check function with provided data points
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check_solution()
