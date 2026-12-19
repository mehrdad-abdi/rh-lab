def max_sum(arr):
    n = len(arr)
    increasing = [arr[i] for i in range(n)]
    decreasing = [arr[i] for i in range(n)]
    
    # Calculate increasing subsequence lengths
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Calculate decreasing subsequence lengths
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    max_sum = 0
    # Calculate bitonic subsequence sum
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum
