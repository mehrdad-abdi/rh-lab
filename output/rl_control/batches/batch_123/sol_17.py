import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the size of the binomial coefficients to sum.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even = 0
    for i in range(n + 1):
        # Calculate binomial coefficient C(n, i)
        bin_coeff = math.comb(n, i)
        # Check if index i is even
        if i % 2 == 0:
            sum_even += bin_coeff
    return sum_even

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
