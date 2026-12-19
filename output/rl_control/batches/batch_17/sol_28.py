import math

def even_binomial_Coeff_Sum(n):
    # Calculate the factorial of (n+1)
    factorial = math.factorial(n+1)
    
    # Calculate the binomial coefficient for even indices
    binomial_coefficient_sum = factorial // (2 ** (n + 1))
    
    return binomial_coefficient_sum

# Test cases to verify the correctness of the function
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
