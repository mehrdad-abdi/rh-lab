def is_majority(nums, n, target):
    count = 0
    for num in nums:
        if num == target:
            count += 1
            if count > n // 2:
                return True
    return False
