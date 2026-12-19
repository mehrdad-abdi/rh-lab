def is_majority(arr, n, target):
    # Count the occurrences of the target element
    count = 0
    for i in range(n):
        if arr[i] == target:
            count += 1
        # If the count exceeds n/2, the target is the majority element
        if count > n // 2:
            return True
    # If no majority element is found, return False
    return False
