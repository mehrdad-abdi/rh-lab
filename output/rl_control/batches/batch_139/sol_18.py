def is_majority(nums, n, element):
    count = nums.count(element)
    return count > n // 2
