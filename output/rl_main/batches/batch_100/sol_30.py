def is_majority(arr, n, target):
    count = 0
    for num in arr:
        if num == target:
            count += 1
        if count > n // 2:
            return True
    return False
