def is_majority(nums, n, target):
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            # Count the occurrences of target in the left half
            left_count = 0
            for i in range(left, mid + 1):
                if nums[i] == target:
                    left_count += 1
            # Count the occurrences of target in the right half
            right_count = 0
            for i in range(mid + 1, right + 1):
                if nums[i] == target:
                    right_count += 1
            # Check if target is the majority element
            if left_count > n // 2 or right_count > n // 2:
                return True
            else:
                return False
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
