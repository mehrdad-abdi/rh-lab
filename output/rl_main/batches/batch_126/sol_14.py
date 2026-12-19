def max_sum(arr):
    n = len(arr)
    dp_increase = [arr[i] for i in range(n)]
    dp_decrease = [arr[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp_increase[i] = max(dp_increase[i], dp_increase[j] + arr[i])
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_decrease[i] = max(dp_decrease[i], dp_decrease[j] + arr[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increase[i] + dp_decrease[i] - arr[i])
    
    return max_sum
