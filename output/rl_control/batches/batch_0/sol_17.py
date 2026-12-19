def max_sum(arr):
    n = len(arr)
    increasing = [1] * n
    decreasing = [1] * n
    
    # Calculate increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + 1:
                increasing[i] = increasing[j] + 1
    
    # Calculate decreasing subsequence
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + 1:
                decreasing[i] = decreasing[j] + 1
    
    # Calculate bitonic subsequence sum
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - 1)
    
    return max_sum
