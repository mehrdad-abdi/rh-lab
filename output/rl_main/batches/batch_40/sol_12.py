def is_majority(arr, n, target):
    count = 0
    for i in range(n):
        if arr[i] == target:
            count += 1
    return count > n // 2
