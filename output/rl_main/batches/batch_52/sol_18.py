def max_sub_array_sum_repeated(arr, k, n):
    max_sub_array_sum = float('-inf')
    current_sub_array_sum = 0
    max_temp_sum = float('-inf')
    for i in range(n):
        current_sub_array_sum += arr[i]
        max_temp_sum = max(max_temp_sum, current_sub_array_sum)
        if current_sub_array_sum < 0:
            current_sub_array_sum = 0
    max_sub_array_sum = max(max_sub_array_sum, max_temp_sum)
    max_sub_array_sum *= k
    return max_sub_array_sum
