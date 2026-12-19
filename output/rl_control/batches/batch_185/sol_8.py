import math

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(n // 2 + 1):
        binomial_coefficient = math.comb(n, i)
        if i % 2 == 0:
            total_sum += binomial_coefficient
    return total_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All tests passed!")

check_solution()
