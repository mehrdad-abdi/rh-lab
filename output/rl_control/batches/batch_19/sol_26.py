def is_majority(arr, n, ele):
    count = 0
    for i in range(n):
        if arr[i] == ele:
            count += 1
    return count > n // 2
