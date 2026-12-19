def max_sum(arr):
    n = len(arr)
    dp_incr = [0] * n
    dp_decr = [0] * n
    
    for i in range(n):
        dp_incr[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_incr[i] = max(dp_incr[i], dp_incr[j] + arr[i])
    
    for i in range(n-1, -1, -1):
        dp_decr[i] = arr[i]
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp_decr[i] = max(dp_decr[i], dp_decr[j] + arr[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_incr[i] + dp_decr[i] - arr[i])
    
    return max_sum
