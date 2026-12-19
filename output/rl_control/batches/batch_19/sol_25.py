def is_majority(nums, n, target):
    left, right = 0, n - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            left = mid + 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    # Check if the target element exists in the array
    if left == n or nums[left] != target:
        return False
    # Check if the target element is the majority element
    return left - 1 > n // 2
