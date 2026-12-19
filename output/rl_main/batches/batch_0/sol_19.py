def max_sum(arr):
    n = len(arr)
    up = [1] * n
    down = [1] * n

    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and up[j] + 1 > up[i]:
                up[i] = up[j] + 1

    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and down[j] + 1 > down[i]:
                down[i] = down[j] + 1

    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, up[i] + down[i] - 1)

    return max_sum
