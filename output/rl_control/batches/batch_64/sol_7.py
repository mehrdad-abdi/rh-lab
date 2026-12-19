import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    # using the property of binomial coefficients
    # The sum of even index binomial coefficients in (2n choose k) is 2^(n-1)
    return 2**(n-1)

# Test the function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
