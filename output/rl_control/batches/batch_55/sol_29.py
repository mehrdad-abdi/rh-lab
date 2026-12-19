def is_majority(nums, n, x):
    # Check if x is the majority element
    count = nums.count(x)
    return count > n // 2
