def max_difference(arr):
    if len(arr) < 2:
        return 0
    
    max_diff = arr[1][1] - arr[0][0]
    for i in range(1, len(arr)):
        max_diff = max(max_diff, arr[i][1] - arr[i-1][0])
    
    return max_diff
