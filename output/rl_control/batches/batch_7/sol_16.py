def is_majority(arr, n, element):
    # Check if the element is at least n/2 positions away from the start and end
    start, end = 0, n-1
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == element:
            # Count elements to the left and right of mid
            left_count = sum(1 for i in range(mid) if arr[i] == element)
            right_count = sum(1 for i in range(mid+1, n) if arr[i] == element)
            # If the element is the majority, return True
            return left_count + right_count >= n/2
        elif arr[mid] < element:
            start = mid + 1
        else:
            end = mid - 1
    # If the element is not found or the count is not n/2, return False
    return False
