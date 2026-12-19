def is_majority(arr, n, element):
    count = 0
    for num in arr:
        if num == element:
            count += 1
            if count > n // 2:
                return True
        else:
            count = 0
    return False
