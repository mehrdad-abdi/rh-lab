def max_sum(arr):
    increasing = [0] * len(arr)
    decreasing = [0] * len(arr)
    
    # Initialize increasing array
    for i in range(len(arr)):
        increasing[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Initialize decreasing array
    for i in range(len(arr) - 1, -1, -1):
        decreasing[i] = arr[i]
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[i] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(len(arr)):
        max_sum_bitonic = max(max_sum_bitonic, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum_bitonic
