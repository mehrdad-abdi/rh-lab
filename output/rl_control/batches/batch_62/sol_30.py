from typing import List

def max_sum(arr: List[int]) -> int:
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize dp arrays for increasing and decreasing subsequence lengths
    inc = [1] * n
    dec = [1] * n
    
    # Calculate lengths of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and inc[i] < inc[j] + 1:
                inc[i] = inc[j] + 1
    
    # Calculate lengths of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dec[i] < dec[j] + 1:
                dec[i] = dec[j] + 1
    
    # Calculate the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        # Sum of increasing subsequence ending at i
        inc_sum = inc[i]
        # Sum of decreasing subsequence starting at i
        dec_sum = dec[i]
        
        # Maximum sum of bitonic subsequence ending at i and starting at i
        max_sum = max(max_sum, inc_sum + dec_sum - arr[i])
    
    return max_sum
