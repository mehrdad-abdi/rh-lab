def max_sum(arr):
    n = len(arr)
    incl = [0] * n
    dec = [0] * n
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                incl[i] = max(incl[i], incl[j] + arr[i])
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dec[i] = max(dec[i], dec[j] + arr[i])
    
    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, incl[i] + dec[i] - arr[i])
    
    return max_sum
