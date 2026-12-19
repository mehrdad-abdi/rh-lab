import math

def zero_count(arr):
    zero_count = arr.count(0)
    non_zero_count = len(arr) - zero_count
    ratio = zero_count / non_zero_count if non_zero_count > 0 else 0
    return ratio

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8], 0.181818),
        ([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8], 0.00),
        ([2, 4, -6, -9, 11, -12, 14, -5, 17], 0.00)
    ]
    
    for arr, expected in test_cases:
        result = zero_count(arr)
        assert math.isclose(result, expected, rel_tol=0.001), f"Failed for {arr}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

# Run the check function to verify the solution
check_solution()
