from typing import List

def zero_count(nums: List[int]) -> float:
    """
    Calculate the ratio of zeroes to non-zeroes in a list of integers.
    
    Args:
    nums: A list of integers.
    
    Returns:
    A float representing the ratio of zeroes to non-zeroes.
    """
    total_numbers = len(nums)
    zero_count = nums.count(0)
    ratio = zero_count / total_numbers
    return ratio
