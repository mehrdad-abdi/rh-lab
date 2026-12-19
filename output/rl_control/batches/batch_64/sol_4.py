from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms in the binomial expansion.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the sum of binomial coefficients at even indices
    return sum(comb(n, k) for k in range(0, n + 1, 2))

# Check function to verify the correctness of the solution
def check():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

# Run the check function to validate the solution
check()
