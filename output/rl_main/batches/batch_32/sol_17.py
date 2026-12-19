def max_difference(arr):
    if len(arr) < 2:
        return 0
    
    max_diff = 0
    min_val = arr[0][0]
    
    for num, _ in arr[1:]:
        max_diff = max(max_diff, num - min_val)
        min_val = min(min_val, num)
    
    return max_diff
