import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(0, n + 1, 2):
        total_sum += math.comb(n, i)
    return total_sum

# Check function with provided data points
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check_function()
