import math

def even_binomial_Coeff_Sum(n):
    # Base case: if n is 0 or 1, the sum of even index binomial coefficients is 1
    if n <= 1:
        return 1
    # Initialize the result to 1 (since binom(0, 0) = 1)
    result = 1
    # Calculate the sum of even index binomial coefficients using the property
    for k in range(1, n + 1, 2):
        result *= (n + 1) // k
    return result

# Test cases to verify the correctness of the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
