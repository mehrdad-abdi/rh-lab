def max_sub_array_sum_repeated(arr, k, n):
    max_sum = arr[0]
    cur_sum = arr[0]
    
    for i in range(1, n * k):
        cur_sum = max(arr[i % n], cur_sum + arr[i % n])
        max_sum = max(max_sum, cur_sum)
    
    return max_sum
