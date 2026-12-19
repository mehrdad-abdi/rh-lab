def is_majority(sorted_array, n, element):
    count = 0
    for num in sorted_array:
        if num == element:
            count += 1
            if count > n // 2:
                return True
    return False
