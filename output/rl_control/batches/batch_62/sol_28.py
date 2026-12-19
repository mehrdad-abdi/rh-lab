def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    max_sum = 0
    
    # Calculate left max
    left_max[0] = arr[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i-1], arr[i])
    
    # Calculate right max
    right_max[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        right_max[i] = max(right_max[i+1], arr[i])
    
    # Calculate max sum of bitonic subsequence
    for i in range(n):
        current_sum = left_max[i-1] + right_max[i+1] - arr[i]
        max_sum = max(max_sum, current_sum)
    
    return max_sum
