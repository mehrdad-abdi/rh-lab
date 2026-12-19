def max_sub_array_sum_repeated(arr, n, k):
    current_max = global_max = arr[0]
    for i in range(1, n * k):
        current_max = max(arr[i % n], current_max + arr[i % n])
        global_max = max(global_max, current_max)
    return global_max
