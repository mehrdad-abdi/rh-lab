from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculates the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of elements.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    total_sum = 0
    # Iterate over the binomial coefficients for even indices
    for k in range(0, n + 1, 2):
        total_sum += comb(n, k)
    return total_sum

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_function()
