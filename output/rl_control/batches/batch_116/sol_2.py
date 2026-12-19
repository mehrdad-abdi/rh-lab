import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the order of the binomial coefficients.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Initialize sum to 0
    sum_even_coeffs = 0
    
    # Iterate through the first n+1 binomial coefficients
    for k in range(n + 1):
        # Calculate the binomial coefficient
        bin_coeff = math.comb(n, k)
        # Check if the index is even
        if k % 2 == 0:
            sum_even_coeffs += bin_coeff
    
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
