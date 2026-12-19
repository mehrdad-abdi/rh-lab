from math import comb

def even_binomial_Coeff_Sum(n):
    total_sum = 0
    for i in range(0, n + 1, 2):
        total_sum += comb(n, i)
    return total_sum

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(4, 8), (6, 32), (2, 2)]
    all_passed = True
    for n, expected in test_cases:
        result = even_binomial_Coeff_Sum(n)
        if result != expected:
            print(f"Test failed for n={n}. Expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

check_solution()
