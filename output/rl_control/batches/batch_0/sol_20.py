def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    
    # Calculate the maximum sum of increasing subsequence ending at each index
    for i in range(n):
        left_max[i] = 0
        for j in range(i):
            if arr[j] < arr[i] and left_max[j] + arr[i] > left_max[i]:
                left_max[i] = left_max[j] + arr[i]
    
    # Calculate the maximum sum of decreasing subsequence starting at each index
    for i in range(n-1, -1, -1):
        right_max[i] = 0
        for j in range(i+1, n):
            if arr[j] < arr[i] and right_max[j] + arr[i] > right_max[i]:
                right_max[i] = right_max[j] + arr[i]
    
    # Calculate the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, left_max[i] + right_max[i] - arr[i])
    
    return max_sum
