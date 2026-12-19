import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using the binomial theorem
    sum_even = 0
    for k in range(0, n + 1, 2):
        sum_even += math.comb(n, k)
    return sum_even

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

check_function()
