import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    :param n: A positive integer representing the number of binomial coefficients to consider.
    :return: The sum of even index binomial coefficients.
    """
    # The sum of even index binomial coefficients for a given n is 2^(n-1)
    return 2**(n-1)

# Check function to verify the correctness of the solution
def check_even_binomial_Coeff_Sum():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

# Running the check function
check_even_binomial_Coeff_Sum()
