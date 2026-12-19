def max_sum(arr):
    n = len(arr)
    # Initialize dp arrays
    inc = [0] * n
    dec = [0] * n
    max_sum = arr[0]
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(n):
        inc[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and inc[i] < inc[j] + arr[i]:
                inc[i] = inc[j] + arr[i]
        max_sum = max(max_sum, inc[i])
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n-1, -1, -1):
        dec[i] = arr[i]
        for j in range(i+1, n):
            if arr[j] < arr[i] and dec[i] < dec[j] + arr[i]:
                dec[i] = dec[j] + arr[i]
        max_sum = max(max_sum, dec[i])
    
    # Calculate the maximum sum of bitonic subsequences
    bitonic_sum = 0
    for i in range(n):
        bitonic_sum = max(bitonic_sum, inc[i] + dec[i] - arr[i])
    
    return bitonic_sum
