import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the size of the binomial coefficients to consider.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even_coeff = 0
    for i in range(0, n + 1, 2):
        sum_even_coeff += math.comb(n, i)
    return sum_even_coeff

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

check_solution()
