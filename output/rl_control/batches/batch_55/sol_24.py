def is_majority(arr, n, x):
    # Iterate through the array to find the first occurrence of x
    start = 0
    while start < n and arr[start] != x:
        start += 1
    if start == n:
        return False
    
    # Find the count of x starting from the first occurrence
    count = 1
    while start + 1 < n and arr[start + 1] == x:
        count += 1
        start += 1
    
    # Check if x's count is greater than n/2
    return count > n // 2
