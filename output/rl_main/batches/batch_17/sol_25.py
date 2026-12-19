import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using the binomial theorem
    return sum(math.comb(n, i) for i in range(0, n + 1, 2))

# Test cases to verify the correctness of the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
