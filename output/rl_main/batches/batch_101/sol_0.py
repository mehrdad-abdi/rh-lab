def max_sum(arr):
    n = len(arr)
    max_ascending = [arr[i] for i in range(n)]
    max_descending = [arr[i] for i in range(n)]
    
    # Fill max_ascending array
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and max_ascending[i] < max_ascending[j] + arr[i]:
                max_ascending[i] = max_ascending[j] + arr[i]
    
    # Fill max_descending array
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and max_descending[i] < max_descending[j] + arr[i]:
                max_descending[i] = max_descending[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_ascending[i] + max_descending[i] - arr[i])
    
    return max_sum_bitonic
