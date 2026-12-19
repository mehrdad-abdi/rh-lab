def max_sum(arr):
    n = len(arr)
    dp_inc = [0] * n
    dp_dec = [0] * n
    
    # Fill dp_inc table
    for i in range(n):
        dp_inc[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_inc[i] = max(dp_inc[i], dp_inc[j] + arr[i])
    
    # Fill dp_dec table
    for i in range(n-1, -1, -1):
        dp_dec[i] = arr[i]
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp_dec[i] = max(dp_dec[i], dp_dec[j] + arr[i])
    
    # Calculate the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_inc[i] + dp_dec[i] - arr[i])
    
    return max_sum_bitonic
