import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of the binomial expansion of (2^n - 1).
    
    Parameters:
    n (int): A positive integer representing the power of 2.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    binomial_sum = 0
    for i in range(0, n + 1, 2):
        binomial_sum += math.comb(2**n, i)
    return binomial_sum

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_function()
