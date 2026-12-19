def max_sum(arr):
    n = len(arr)
    increasing = [arr[i] for i in range(n)]
    decreasing = [arr[i] for i in range(n)]
    
    # Calculate increasing subsequence lengths
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                increasing[i] = max(increasing[i], increasing[j] + arr[i])
    
    # Calculate decreasing subsequence lengths
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + arr[i])
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = float('-inf')
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum_bitonic
