def is_majority(arr, n, k):
    count = 0
    for i in range(n):
        if arr[i] == k:
            count += 1
            if count > n // 2:
                return True
    return False
