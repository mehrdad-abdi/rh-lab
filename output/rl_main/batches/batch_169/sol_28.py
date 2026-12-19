def max_sub_array_sum_repeated(arr, n, k):
    current_max = overall_max = arr[0]
    for i in range(1, n * k):
        current_max = max(arr[i % n], current_max + arr[i % n])
        overall_max = max(overall_max, current_max)
    return overall_max
