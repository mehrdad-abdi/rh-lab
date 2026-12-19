def max_sum(arr):
    n = len(arr)
    increasing = [1] * n
    decreasing = [1] * n
    
    # Compute increasing subsequence lengths
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + 1:
                increasing[i] = increasing[j] + 1
    
    # Compute decreasing subsequence lengths
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + 1:
                decreasing[i] = decreasing[j] + 1
    
    # Compute bitonic subsequence sums
    bitonic = [increasing[i] + decreasing[i] - 1 for i in range(n)]
    
    # Return the maximum bitonic subsequence sum
    return max(bitonic)
