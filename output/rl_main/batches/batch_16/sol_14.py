def max_sum(arr):
    n = len(arr)
    dp_inc = [0] * n
    dp_dec = [0] * n

    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j] and dp_inc[i] < dp_inc[j] + arr[i]:
                dp_inc[i] = dp_inc[j] + arr[i]

    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if arr[i] > arr[j] and dp_dec[i] < dp_dec[j] + arr[i]:
                dp_dec[i] = dp_dec[j] + arr[i]

    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_inc[i] + dp_dec[i] - arr[i])

    return max_sum
