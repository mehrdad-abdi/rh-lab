def is_majority(nums, n, target):
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            # Check for the majority element on both sides
            count = 1
            i = mid - 1
            while i >= 0 and nums[i] == target:
                count += 1
                i -= 1
            j = mid + 1
            while j < n and nums[j] == target:
                count += 1
                j += 1
            return count > n // 2
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
