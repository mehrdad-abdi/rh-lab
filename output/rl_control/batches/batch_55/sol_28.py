def is_majority(nums, n, x):
    mid = n // 2
    if nums[mid] == x:
        count = 0
        for num in nums:
            if num == x:
                count += 1
        return count > mid
    else:
        return False
