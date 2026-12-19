def max_sub_array_sum_repeated(arr, k, n):
    max_so_far = max_current = arr[0]
    for i in range(1, 2 * n):
        max_current = max(arr[i], max_current + arr[i])
        max_so_far = max(max_so_far, max_current)
    return max_so_far
