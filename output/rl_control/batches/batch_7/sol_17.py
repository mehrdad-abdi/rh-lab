def is_majority(arr, n, ele):
    left, right = 0, n - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == ele:
            left = mid + 1
        elif arr[mid] < ele:
            left = mid + 1
        else:
            right = mid - 1
    return (left - 1) >= n // 2
