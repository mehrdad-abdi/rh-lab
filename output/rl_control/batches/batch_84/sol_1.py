import math

def even_binomial_Coeff_Sum(n):
    """
    Calculates the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even_coeffs = 0
    # Calculate the binomial coefficient for each even index
    for i in range(0, n + 1, 2):
        sum_even_coeffs += math.comb(n, i)
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_function()
