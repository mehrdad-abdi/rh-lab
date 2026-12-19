def is_majority(nums, n, target):
    left, right = 0, n - 1
    
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            # Check if the target is the majority element
            if mid == 0 or nums[mid - 1] != target:
                return True
            else:
                right = mid - 2  # Move left to check if there's another occurrence on the left side
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False
