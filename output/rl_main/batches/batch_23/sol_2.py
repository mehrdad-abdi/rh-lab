def max_sub_array_sum_repeated(arr, k, n):
    current_sum, max_sum = 0, 0
    for i in range(n):
        current_sum += arr[i]
        if current_sum < 0:
            current_sum = 0
        if current_sum > max_sum:
            max_sum = current_sum
    return max_sum * k
