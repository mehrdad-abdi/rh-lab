def max_sub_array_sum_repeated(arr, n, k):
    max_current = max_global = arr[0]
    for i in range(1, n * k):
        max_current = max(arr[i], max_current + arr[i])
        max_global = max(max_global, max_current)
    return max_global
