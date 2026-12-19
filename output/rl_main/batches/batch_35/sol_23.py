def max_sum(arr):
    n = len(arr)
    increasing = [0] * n
    decreasing = [0] * n
    max_sum = 0
    
    # Calculate increasing subsequence lengths
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j]:
                increasing[i] = max(increasing[i], increasing[j] + 1)
    
    # Calculate decreasing subsequence lengths
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + 1)
    
    # Find the maximum sum of a bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - 1)
    
    return max_sum
