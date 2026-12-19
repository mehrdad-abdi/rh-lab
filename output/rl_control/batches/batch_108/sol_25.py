from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even_coeffs = 0
    for k in range(n + 1):
        if k % 2 == 0:
            sum_even_coeffs += comb(n, k)
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
