def max_sum(arr):
    n = len(arr)
    dp_increase = [0] * n
    dp_decrease = [0] * n
    
    # Build the DP array for increasing subsequences
    for i in range(n):
        dp_increase[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_increase[i] = max(dp_increase[i], dp_increase[j] + arr[i])
    
    # Build the DP array for decreasing subsequences
    for i in range(n - 1, -1, -1):
        dp_decrease[i] = arr[i]
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                dp_decrease[i] = max(dp_decrease[i], dp_decrease[j] + arr[i])
    
    # Calculate the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increase[i] + dp_decrease[i] - arr[i])
    
    return max_sum
