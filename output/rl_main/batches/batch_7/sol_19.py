def is_majority(nums, n, x):
    l = 0
    r = n - 1
    while l < r:
        mid = l + (r - l) // 2
        if nums[mid] == x:
            l = mid + 1
        elif nums[mid] > x:
            r = mid
        else:
            l = mid + 1
    return l > n // 2
