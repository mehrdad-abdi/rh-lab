def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = max_current = arr[0]
    for i in range(1, n):
        max_current = max(arr[i], max_current + arr[i])
        max_so_far = max(max_so_far, max_current)
    max_total = max_so_far * k
    max_sub_array_sum = float('-inf')
    for i in range(n):
        max_sub_array_sum = max(max_sub_array_sum, max_so_far - arr[i] + arr[i] * (k - 1))
    return max(max_total, max_sub_array_sum)
