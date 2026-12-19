import math

def even_binomial_Coeff_Sum(n):
    # Initialize sum of even index binomial coefficients
    sum_even_binomials = 0
    
    # Calculate the binomial coefficient for each even index
    for i in range(0, n + 1, 2):
        binomial_coefficient = math.comb(n, i)
        sum_even_binomials += binomial_coefficient
    
    return sum_even_binomials

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
