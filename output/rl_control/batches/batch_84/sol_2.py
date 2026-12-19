import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer
    
    Returns:
    int: The sum of even index binomial coefficients
    """
    # Calculate the binomial coefficient for the middle element
    middle_element = math.comb(n, n // 2)
    
    # Sum the binomial coefficients at even indices
    even_sum = 0
    for i in range(0, n + 1, 2):
        even_sum += math.comb(n, i)
    
    return even_sum

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(4, 8), (6, 32), (2, 2)]
    for n, expected in test_cases:
        result = even_binomial_Coeff_Sum(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed.")

# Run the check function
check_solution()
