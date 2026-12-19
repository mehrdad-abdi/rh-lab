def max_sum(arr):
    increasing = [arr[i] for i in range(len(arr))]
    decreasing = [arr[i] for i in range(len(arr))]

    for i in range(1, len(arr)):
        for j in range(i):
            if arr[j] < arr[i] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]

    for i in range(len(arr) - 2, -1, -1):
        for j in range(i + 1, len(arr)):
            if arr[j] > arr[i] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]

    max_sum = 0
    for i in range(len(arr)):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])

    return max_sum
