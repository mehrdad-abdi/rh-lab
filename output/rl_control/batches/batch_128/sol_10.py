import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.

    Args:
    arr (list): A list of integers.

    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    zero_count = arr.count(0)
    non_zero_count = sum(1 for num in arr if num != 0)
    if non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count

# Check function with provided data points
def check_solution():
    test_cases = [
        ([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8], 0.181818),
        ([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8], 0.00),
        ([2, 4, -6, -9, 11, -12, 14, -5, 17], 0.00)
    ]

    all_passed = True
    for arr, expected in test_cases:
        result = zero_count(arr)
        if not math.isclose(result, expected, rel_tol=0.001):
            print(f"Test failed for {arr}. Expected {expected}, got {result}")
            all_passed = False

    if all_passed:
        print("All tests passed!")

check_solution()
