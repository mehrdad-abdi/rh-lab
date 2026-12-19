def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(len(arr) * k):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
            
    return max_sum
