from math import comb

def even_binomial_Coeff_Sum(n):
    total = 0
    for i in range(0, n+1, 2):
        total += comb(n, i)
    return total

# Check function to verify the correctness of the solution
def check_function():
    assert even_binomial_Coeff_Sum(4) == 8
    assert even_binomial_Coeff_Sum(6) == 32
    assert even_binomial_Coeff_Sum(2) == 2
    print("All test cases passed!")

check_function()
