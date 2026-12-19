from typing import List

def is_majority(nums: List[int], n: int, element: int) -> bool:
    count = 0
    for num in nums:
        if num == element:
            count += 1
        if count > n // 2:
            return True
    return False
