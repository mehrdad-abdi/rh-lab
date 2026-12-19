def is_majority(arr, n, element):
    left = 0
    right = n - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == element:
            count = 0
            for i in range(mid, n):
                if arr[i] == element:
                    count += 1
            if count > n // 2:
                return True
            else:
                left = mid + 1
        elif arr[mid] < element:
            left = mid + 1
        else:
            right = mid - 1
    return False
