def is_majority(nums, n, target):
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            # Count the occurrences of the target element
            count = nums[mid:]
            for i in range(1, len(count)):
                if count[i] != target:
                    break
            else:
                return True
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
