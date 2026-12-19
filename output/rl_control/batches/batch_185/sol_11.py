import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for k in range(n // 2 + 1):
        total_sum += math.comb(n, 2 * k)
    return total_sum

# Check function with provided data points
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8, "Test case 1 failed"
    assert even_binomial_Coeff_Sum(6) == 32, "Test case 2 failed"
    assert even_binomial_Coeff_Sum(2) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_function()
