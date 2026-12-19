import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Initialize the result to 1 (since the binomial coefficient of 0 is 1)
    result = 1
    
    # Calculate the sum of even index binomial coefficients using the property of binomial coefficients
    for i in range(1, n // 2 + 1):
        result *= math.comb(n, 2 * i)
    
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_function()
