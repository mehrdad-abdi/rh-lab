def is_majority(arr, n, element):
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == element:
            if mid == 0 or arr[mid - 1] != element:
                return True
            right = mid - 1
        elif arr[mid] < element:
            left = mid + 1
        else:
            right = mid - 1
    return False
