def is_majority(nums, n, target):
    left, right = 0, n - 1
    
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            count = 0
            for i in range(mid, n):
                if nums[i] == target:
                    count += 1
                else:
                    break
            if count > n // 2:
                return True
            else:
                left = mid + 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return False
