from itertools import repeat
from typing import List

def max_sub_array_sum_repeated(arr: List[int], n: int, k: int) -> int:
    max_sum = float('-inf')
    for i in range(k):
        for window in repeat(arr, n):
            current_sum = 0
            for num in window:
                current_sum += num
                max_sum = max(max_sum, current_sum)
    return max_sum
