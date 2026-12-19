from typing import List

def is_majority(arr: List[int], n: int, element: int) -> bool:
    count = 0
    for i in range(n):
        if arr[i] == element:
            count += 1
    return count > n // 2
