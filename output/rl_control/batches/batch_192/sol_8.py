def is_majority(nums, n, target):
    count = 0
    for num in nums:
        if num == target:
            count += 1
            if count > n // 2:
                return True
        else:
            count = 0
    return False

# Check function with provided data points
assert is_majority([1, 2, 3, 3, 3, 3, 10], 7, 3) == True
assert is_majority([1, 1, 2, 4, 4, 4, 6, 6], 8, 4) == False
assert is_majority([1, 1, 1, 2, 2], 5, 1) == True
assert is_majority([1, 1, 2, 2], 5, 1) == False
