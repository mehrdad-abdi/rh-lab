import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer
    
    Returns:
    int: The sum of even index binomial coefficients
    """
    # Initialize the result
    result = 0
    # Calculate the sum of even index binomial coefficients using the binomial coefficient formula
    for i in range(0, n + 1, 2):
        result += math.comb(n, i)
    return result

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

# Run the check function
check_solution()
