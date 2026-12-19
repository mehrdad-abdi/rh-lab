import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer
    
    Returns:
    int: The sum of even index binomial coefficients
    """
    total_sum = 0
    for k in range(0, n + 1, 2):
        total_sum += math.comb(n, k)
    return total_sum

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_function()
