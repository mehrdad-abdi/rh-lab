from typing import List

def is_majority(nums: List[int], n: int, target: int) -> bool:
    count = 0
    for num in nums:
        if num == target:
            count += 1
            if count > n // 2:
                return True
        else:
            count = 0
    return False
