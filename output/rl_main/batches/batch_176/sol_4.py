def max_sum(arr):
    n = len(arr)
    lis = [arr[0]] * n
    lds = [arr[n-1]] * n

    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                lis[i] = max(lis[i], lis[j] + arr[i])

    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                lds[i] = max(lds[i], lds[j] + arr[i])

    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, lis[i] + lds[i] - arr[i])

    return max_sum
