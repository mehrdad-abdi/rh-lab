from typing import List

def zero_count(arr: List[int]) -> float:
    non_zero_count = sum(1 for num in arr if num != 0)
    zero_count = len(arr) - non_zero_count
    if zero_count == 0:
        return 0.0
    else:
        return zero_count / non_zero_count
