def is_majority(nums, n, target):
    start = 0
    end = n - 1
    while start <= end:
        mid = (start + end) // 2
        if nums[mid] == target:
            left_count = mid
            right_count = n - 1 - mid
            if left_count > right_count:
                return True
            start = mid + 1
        elif nums[mid] < target:
            start = mid + 1
        else:
            end = mid - 1
    return False
