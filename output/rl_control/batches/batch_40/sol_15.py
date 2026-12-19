def is_majority(nums, n, target):
    start, end = 0, n - 1
    
    while start <= end:
        mid = (start + end) // 2
        if nums[mid] == target:
            # Check if the target is the majority element
            if mid == 0 or nums[mid - 1] != target:
                return True
            else:
                end = mid - 1
        elif nums[mid] < target:
            start = mid + 1
        else:
            end = mid - 1
            
    return False
