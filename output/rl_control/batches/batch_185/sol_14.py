import math

def even_binomial_Coeff_Sum(n):
    # Initialize sum of even index binomial coefficients
    sum_even = 0
    # Calculate the number of binomial coefficients for n
    num_coefficients = 2 ** n
    # Calculate each binomial coefficient and add it if its index is even
    for k in range(n + 1):
        coeff = math.comb(n, k)
        if k % 2 == 0:
            sum_even += coeff
    return sum_even

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
