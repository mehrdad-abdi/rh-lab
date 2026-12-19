def max_sum(arr):
    n = len(arr)
    dp_inc = [arr[i] for i in range(n)]
    dp_dec = [arr[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp_inc[i] = max(dp_inc[i], dp_inc[j] + arr[i])
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                dp_dec[i] = max(dp_dec[i], dp_dec[j] + arr[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_inc[i] + dp_dec[i] - arr[i])
    
    return max_sum
