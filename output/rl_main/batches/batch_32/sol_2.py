from typing import List

def max_sub_array_sum_repeated(arr: List[int], k: int, n: int) -> int:
    max_sum = arr[0]
    curr_sum = arr[0]
    
    for i in range(1, n * k):
        curr_sum = max(arr[i % n], curr_sum + arr[i % n])
        max_sum = max(max_sum, curr_sum)
    
    return max_sum
