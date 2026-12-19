import math
from typing import List

def zero_count(arr: List[int]) -> float:
    zero_count = sum(1 for num in arr if num == 0)
    non_zero_count = len(arr) - zero_count
    return zero_count / non_zero_count
