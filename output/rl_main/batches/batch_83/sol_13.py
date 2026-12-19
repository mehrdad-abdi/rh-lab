def max_sum(arr):
    n = len(arr)
    max_sum = arr[0]
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and (i == n - 1 or arr[i + 1] < arr[i]):
                max_sum = max(max_sum, arr[j] + arr[i])
    return max_sum
