def is_majority(sorted_array, n, target):
    count = 0
    for num in sorted_array:
        if num == target:
            count += 1
        else:
            count = 0
        if count > n // 2:
            return True
    return False
