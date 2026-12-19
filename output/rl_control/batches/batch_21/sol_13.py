def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    # using the property of binomial coefficients
    return 2 ** (n - 1)

# Test cases to verify the correctness of the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
