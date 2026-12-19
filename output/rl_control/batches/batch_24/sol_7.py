from typing import List

def zero_count(numbers: List[int]) -> float:
    """
    Calculate the ratio of zeroes to non-zeroes in the given list of integers.

    Parameters:
    - numbers: List[int] - A list of integers.

    Returns:
    - float: The ratio of zeroes to non-zeroes, rounded to 5 decimal places.
    """
    zeroes = numbers.count(0)
    non_zeroes = len(numbers) - zeroes
    return round(zeroes / non_zeroes, 5)
