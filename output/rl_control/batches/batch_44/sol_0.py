def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(n):
        current_sum += arr[i]
        max_sum = max(max_sum, current_sum)
        
        if current_sum < 0:
            current_sum = 0
    
    # If there is no positive sum, return the maximum negative sum
    return max_sum if max_sum > 0 else max(arr) * k
