def is_majority(nums, n, target):
    if n % 2 == 0:
        return nums[n // 2] == target or nums[n // 2 - 1] == target
    else:
        return nums[n // 2] == target
