import math

def even_binomial_Coeff_Sum(n):
    # Initialize the sum to 1 because C(n,0) = 1
    sum_even = 1
    # Calculate the sum of even index binomial coefficients using the property of binomial coefficients
    for i in range(2, n + 1, 2):
        sum_even += math.comb(n, i)
    return sum_even

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
