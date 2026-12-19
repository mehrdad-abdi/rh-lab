from typing import List

def is_majority(nums: List[int], n: int, target: int) -> bool:
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            count = 0
            # Count all occurrences of the target in the sorted array
            while mid < n and nums[mid] == target:
                count += 1
                mid += 1
            # Check if the count is more than n/2
            return count > n // 2
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
