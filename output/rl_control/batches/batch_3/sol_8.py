def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    cur_sum = 0
    
    for i in range(n):
        cur_sum += arr[i]
        max_sum = max(max_sum, cur_sum)
        
        if cur_sum < 0:
            cur_sum = 0
    
    return max_sum * k
