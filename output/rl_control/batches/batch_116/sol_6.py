import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using the binomial theorem
    sum_even_coeffs = 0
    for k in range(n + 1):
        if k % 2 == 0:
            sum_even_coeffs += math.comb(n, k)
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check_function()
