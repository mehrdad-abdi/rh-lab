def max_sum(arr):
    n = len(arr)
    dp_up = [arr[i] for i in range(n)]
    dp_down = [arr[i] for i in range(n)]
    
    # Calculate maximum sum up to each element
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp_up[i] = max(dp_up[i], dp_up[j] + arr[i])
    
    # Calculate maximum sum down from each element
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_down[i] = max(dp_down[i], dp_down[j] + arr[i])
    
    # Calculate the maximum sum of a bitonic subsequence
    max_bitonic = 0
    for i in range(n):
        max_bitonic = max(max_bitonic, dp_up[i] + dp_down[i] - arr[i])
    
    return max_bitonic
