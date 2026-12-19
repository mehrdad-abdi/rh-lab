from math import comb

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of indices to consider.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    total_sum = 0
    for i in range(0, n + 1, 2):
        total_sum += comb(n, i)
    return total_sum

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(4, 8), (6, 32), (2, 2)]
    for input_n, expected_output in test_cases:
        assert even_binomial_Coeff_Sum(input_n) == expected_output, f"Test failed for input {input_n}. Expected {expected_output}, got {even_binomial_Coeff_Sum(input_n)}"
    print("All tests passed!")

check_function()
