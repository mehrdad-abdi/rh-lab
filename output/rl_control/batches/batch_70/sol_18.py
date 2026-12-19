def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize the dp arrays for increasing and decreasing subsequences
    increasing = [arr[i] for i in range(n)]
    decreasing = [arr[i] for i in range(n)]
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum
