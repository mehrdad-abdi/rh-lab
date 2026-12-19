from typing import List
import math

def zero_count(arr: List[int]) -> float:
    total_zeros = arr.count(0)
    total_non_zeros = len(arr) - total_zeros
    return total_zeros / total_non_zeros if total_non_zeros != 0 else 0.0
