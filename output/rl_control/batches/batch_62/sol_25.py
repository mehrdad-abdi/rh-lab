def max_sum(arr):
    n = len(arr)
    # Create an array to store the maximum sum of increasing subsequence ending at each index
    inc = [arr[i] for i in range(n)]
    # Create an array to store the maximum sum of decreasing subsequence ending at each index
    dec = [arr[i] for i in range(n)]
    
    # Fill inc array
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and inc[i] < inc[j] + arr[i]:
                inc[i] = inc[j] + arr[i]
    
    # Fill dec array
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dec[i] < dec[j] + arr[i]:
                dec[i] = dec[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, inc[i] + dec[i] - arr[i])
    
    return max_sum_bitonic
