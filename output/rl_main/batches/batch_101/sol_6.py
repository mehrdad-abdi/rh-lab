def max_sum(arr):
    n = len(arr)
    dp_increase = [0] * n
    dp_decrease = [0] * n
    
    # Fill dp_increase array
    for i in range(n):
        dp_increase[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i]:
                dp_increase[i] = max(dp_increase[i], dp_increase[j] + arr[i])
    
    # Fill dp_decrease array
    for i in range(n-1, -1, -1):
        dp_decrease[i] = arr[i]
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_decrease[i] = max(dp_decrease[i], dp_decrease[j] + arr[i])
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_increase[i] + dp_decrease[i] - arr[i])
    
    return max_sum_bitonic
