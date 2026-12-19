def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = max_current = arr[0]
    for i in range(1, n*k):
        max_current = max(arr[i%n], max_current + arr[i%n])
        max_so_far = max(max_so_far, max_current)
    return max_so_far
