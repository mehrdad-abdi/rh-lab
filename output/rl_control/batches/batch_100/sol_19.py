from typing import List

def zero_count(arr: List[int]) -> float:
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    :param arr: List[int] - The array of integers to analyze.
    :return: float - The ratio of zeroes to non-zeroes, rounded to 4 decimal places.
    """
    zeroes = arr.count(0)
    non_zeroes = len(arr) - zeroes
    if non_zeroes == 0:
        return 0.0000
    return round(zeroes / non_zeroes, 4)

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
