import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number to calculate the sum for.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    total_sum = 0
    for k in range(n + 1):
        binomial_coefficient = math.comb(n, k)
        if k % 2 == 0:
            total_sum += binomial_coefficient
    return total_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check_solution()
