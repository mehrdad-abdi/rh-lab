def is_majority(nums, n, element):
    count = 0
    for num in nums:
        if num == element:
            count += 1
    return count > n // 2
