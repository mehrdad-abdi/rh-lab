def is_majority(arr, n, x):
    low, high = 0, n - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == x:
            count = 0
            i = mid
            while i >= 0 and arr[i] == x:
                count += 1
                i -= 1
            i = mid + 1
            while i < n and arr[i] == x:
                count += 1
                i += 1
            if count > n // 2:
                return True
            else:
                return False
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return False
