def max_sum(arr):
    n = len(arr)
    max_sum = [[0] * n for _ in range(n)]
    
    # Calculate maximum sum for each subsequence ending at each element
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j]:
                max_sum[i][j] = max(max_sum[i][j], max_sum[j][i] + arr[i])
    
    # Calculate maximum sum for each subsequence starting at each element
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                max_sum[i][j] = max(max_sum[i][j], max_sum[j][i] + arr[i])
    
    # Find the maximum sum of any bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        for j in range(n):
            if arr[i] == arr[j] and max_sum[i][j] > max_bitonic_sum:
                max_bitonic_sum = max_sum[i][j]
    
    return max_bitonic_sum
