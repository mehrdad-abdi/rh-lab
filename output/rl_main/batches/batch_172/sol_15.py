def max_sub_array_sum_repeated(arr, n, k):
    max_sum = arr[0]
    current_sum = arr[0]
    
    for i in range(1, n*k):
        current_sum = max(arr[i%n], current_sum + arr[i%n])
        max_sum = max(max_sum, current_sum)
    
    return max_sum
