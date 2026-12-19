import math

def zero_count(numbers):
    """
    Calculate the ratio of zeroes to non-zero elements in an array of integers.

    :param numbers: List of integers.
    :return: Ratio of zeroes to non-zero elements as a float.
    """
    zero_count = numbers.count(0)
    total_count = len(numbers)
    ratio = zero_count / total_count if total_count != 0 else 0
    return ratio

# Test cases
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
