def is_majority(nums, n, x):
    count = 0
    for i in range(n):
        if nums[i] == x:
            count += 1
        if count > n // 2:
            return True
    return False
