def is_majority(nums, n, element):
    count = 0
    for num in nums:
        if num == element:
            count += 1
            if count > n // 2:
                return True
    return False

# Check function with provided data points
def check_solution():
    assert is_majority([1, 2, 3, 3, 3, 3, 10], 7, 3) == True
    assert is_majority([1, 1, 2, 4, 4, 4, 6, 6], 8, 4) == False
    assert is_majority([1, 1, 1, 2, 2], 5, 1) == True
    assert is_majority([1, 1, 2, 2], 5, 1) == False
    print("All tests passed!")

check_solution()
