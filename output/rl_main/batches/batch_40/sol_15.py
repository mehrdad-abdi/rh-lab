from typing import List

def is_majority(nums: List[int], n: int, target: int) -> bool:
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            # Check if the target is a majority element by counting occurrences
            count = 0
            for i in range(mid, n):
                if nums[i] == target:
                    count += 1
            if count > n // 2:
                return True
            # If not, move the left pointer to the right of mid
            left = mid + 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
