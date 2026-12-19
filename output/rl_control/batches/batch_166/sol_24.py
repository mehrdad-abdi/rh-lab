from math import comb

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(0, n + 1, 2):
        total_sum += comb(n, i)
    return total_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

check_solution()
