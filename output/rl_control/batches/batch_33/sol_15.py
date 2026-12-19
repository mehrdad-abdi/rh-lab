def is_majority(nums, n, target):
    count = 0
    for num in nums:
        if num == target:
            count += 1
        else:
            count -= 1
        if count < 0:
            return False
    return count > n // 2
