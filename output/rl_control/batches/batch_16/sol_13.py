def max_sum(arr):
    n = len(arr)
    left = [0] * n
    right = [0] * n
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i] and left[i] < left[j] + arr[i]:
                left[i] = left[j] + arr[i]
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i] and right[i] < right[j] + arr[i]:
                right[i] = right[j] + arr[i]
    
    # Calculate the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, left[i] + right[i] - arr[i])
    
    return max_sum
