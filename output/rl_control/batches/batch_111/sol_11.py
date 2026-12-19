def is_majority(nums, n, element):
    count = 0
    for num in nums:
        if num == element:
            count += 1
            if count > n // 2:
                return True
    return False
