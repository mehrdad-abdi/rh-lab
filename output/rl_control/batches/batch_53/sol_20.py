def max_sum(arr):
    n = len(arr)
    # Initialize the dp array for increasing subsequence
    increasing = [arr[i] for i in range(n)]
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Initialize the dp array for decreasing subsequence
    decreasing = [arr[i] for i in range(n)]
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    # Calculate the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum
