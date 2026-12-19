from typing import List

def zero_count(arr: List[int]) -> float:
    non_zero_count = sum(1 for x in arr if x != 0)
    zero_count = sum(1 for x in arr if x == 0)
    return zero_count / non_zero_count if non_zero_count != 0 else 0.0
