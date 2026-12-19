import math

def even_binomial_Coeff_Sum(n):
    # Initialize the sum of even index binomial coefficients
    sum_even_coeffs = 0
    
    # Calculate the binomial coefficient for each even index
    for k in range(0, n + 1, 2):
        # Calculate the binomial coefficient C(n, k)
        binomial_coeff = math.comb(n, k)
        # Add to the sum
        sum_even_coeffs += binomial_coeff
    
    return sum_even_coeffs

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
