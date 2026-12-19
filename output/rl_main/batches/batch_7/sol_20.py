def is_majority(sorted_array, n, target):
    count = 0
    for i in range(n):
        if sorted_array[i] == target:
            count += 1
            if count > n // 2:
                return True
    return False
