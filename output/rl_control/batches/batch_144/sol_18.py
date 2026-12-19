import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms in the binomial expansion.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    sum_even_coeff = 0
    for i in range(n // 2 + 1):
        # Calculate the binomial coefficient using math.comb
        binom_coeff = math.comb(n, 2 * i)
        sum_even_coeff += binom_coeff
    return sum_even_coeff

# Check function to verify the correctness of the solution
def check():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check()
