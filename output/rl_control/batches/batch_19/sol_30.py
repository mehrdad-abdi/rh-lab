def is_majority(arr, n, x):
    # Check if the given element 'x' is greater than the length of the array
    # Since 'x' cannot be a majority element if it's greater than the array length
    if x > n:
        return False
    
    # Initialize counters
    count = 0
    # Iterate through the array
    for i in range(n):
        # If the current element is equal to 'x', increment the counter
        if arr[i] == x:
            count += 1
    # Check if the count is greater than n/2
    return count > n // 2
