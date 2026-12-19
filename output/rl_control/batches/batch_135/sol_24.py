import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients in the nth row of Pascal's triangle.
    
    :param n: A positive integer representing the row in Pascal's triangle.
    :return: The sum of even index binomial coefficients.
    """
    sum_even = 0
    for k in range(n // 2 + 1):
        bin_coeff = math.comb(n, 2 * k)
        sum_even += bin_coeff
    return sum_even

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(4, 8), (6, 32), (2, 2)]
    for n, expected in test_cases:
        result = even_binomial_Coeff_Sum(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed.")

check_function()
