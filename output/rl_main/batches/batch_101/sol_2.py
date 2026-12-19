def max_sum(arr):
    n = len(arr)
    max_increasing = [arr[i] for i in range(n)]
    max_decreasing = [arr[i] for i in range(n)]
    max_sum_bitonic = arr[0]

    for i in range(1, n):
        max_increasing[i] = max(max_increasing[i-1], arr[i])
        max_decreasing[n-i-1] = max(max_decreasing[n-i], arr[n-i-1])

    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_increasing[i] + max_decreasing[i] - arr[i])

    return max_sum_bitonic
