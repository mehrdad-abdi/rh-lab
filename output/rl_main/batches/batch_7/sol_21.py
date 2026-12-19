def is_majority(arr, n, element):
    left = 0
    right = n - 1
    count = 0

    # Find the first occurrence of the element
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == element:
            right = mid - 1
        elif arr[mid] < element:
            left = mid + 1
        else:
            right = mid - 1

    # Check if the element is the majority
    count = right + 1
    if count > n // 2:
        return True
    else:
        return False
