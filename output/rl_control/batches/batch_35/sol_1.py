import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients in the binomial expansion of (2^n)^(n//2).

    :param n: A positive integer
    :return: The sum of even index binomial coefficients
    """
    # Calculate the sum of binomial coefficients
    sum_even = 2**(n//2)
    return sum_even

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        4: 8,
        6: 32,
        2: 2,
    }
    
    for n, expected in test_cases.items():
        result = even_binomial_Coeff_Sum(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
