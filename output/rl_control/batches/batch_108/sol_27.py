import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients of a given number n.
    
    :param n: A positive integer
    :return: The sum of even index binomial coefficients
    """
    # Calculate the binomial coefficients for the even indices
    even_sum = 0
    for k in range(0, n + 1, 2):
        even_sum += math.comb(n, k)
    return even_sum

# Check function with provided data points
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_function()
