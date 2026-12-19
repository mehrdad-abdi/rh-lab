import math

def zero_count(numbers):
    zero_count = numbers.count(0)
    non_zero_count = sum(1 for num in numbers if num != 0)
    if zero_count == 0 or non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count

# Check function to verify the correctness of the solution
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All tests passed!")

check_solution()
