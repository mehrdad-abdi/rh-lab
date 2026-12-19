from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer representing the input for which to calculate the sum of even index binomial coefficients.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    total_sum = 0
    for i in range(0, n + 1, 2):
        total_sum += comb(n, i)
    return total_sum

# Check function with provided data points
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

check_function()
