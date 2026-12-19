from math import comb

def even_binomial_Coeff_Sum(n):
    sum_even_coeffs = 0
    for i in range(0, n + 1, 2):
        sum_even_coeffs += comb(n, i)
    return sum_even_coeffs

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed.")

check_function()
