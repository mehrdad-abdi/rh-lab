import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even_coeffs = 0
    for i in range(n + 1):
        # Calculate binomial coefficient C(n, i)
        binom_coeff = math.comb(n, i)
        # Check if the index i is even
        if i % 2 == 0:
            sum_even_coeffs += binom_coeff
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

# Run the check function
check_function()
