def is_majority(nums, n, target):
    left = 0
    right = n - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        # If target is at the middle, check the count on both sides
        if nums[mid] == target:
            left = mid - 1
            right = mid + 1
            count = 1
            while left >= 0 and nums[left] == target:
                count += 1
                left -= 1
            while right < n and nums[right] == target:
                count += 1
                right += 1
            return count > n // 2
        # If target is less than the middle, check the right side
        elif nums[mid] < target:
            left = mid + 1
        # If target is greater than the middle, check the left side
        else:
            right = mid - 1
    
    return False
