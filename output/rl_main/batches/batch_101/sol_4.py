def max_sum(arr):
    n = len(arr)
    dp1 = [0] * n
    dp2 = [0] * n
    
    # Calculate the maximum sum of increasing subsequence ending at each index
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp1[i] = max(dp1[i], dp1[j] + arr[i])
    
    # Calculate the maximum sum of decreasing subsequence starting at each index
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp2[i] = max(dp2[i], dp2[j] + arr[i])
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp1[i] + dp2[i] - arr[i])
    
    return max_sum
