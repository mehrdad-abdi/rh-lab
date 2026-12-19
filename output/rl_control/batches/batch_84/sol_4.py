import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of the binomial expansion of (2n choose n).

    Args:
    n (int): A positive integer.

    Returns:
    int: The sum of even index binomial coefficients.
    """
    binomial_coefficients_sum = 0
    for k in range(0, n + 1, 2):
        binomial_coefficient = math.comb(2 * n, k)
        binomial_coefficients_sum += binomial_coefficient
    return binomial_coefficients_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

# Run the check function
check_solution()
