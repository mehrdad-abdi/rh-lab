def max_sum(arr):
    n = len(arr)
    dp_increasing = [1] * n
    dp_decreasing = [1] * n
    
    # Find the longest increasing subsequence starting from each element
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp_increasing[j] + 1 > dp_increasing[i]:
                dp_increasing[i] = dp_increasing[j] + 1
    
    # Find the longest decreasing subsequence starting from each element
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[j] > arr[i] and dp_decreasing[j] + 1 > dp_decreasing[i]:
                dp_decreasing[i] = dp_decreasing[j] + 1
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increasing[i] + dp_decreasing[i] - 1)
    
    return max_sum
