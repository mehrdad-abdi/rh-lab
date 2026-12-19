def max_sum(arr):
    # Initialize the dp arrays
    increasing = [arr[0]] * len(arr)
    decreasing = [arr[-1]] * len(arr)

    # Fill the increasing dp array
    for i in range(1, len(arr)):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]

    # Fill the decreasing dp array
    for i in range(len(arr) - 2, -1, -1):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]

    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(len(arr)):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])

    return max_sum
