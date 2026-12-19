def max_difference(arr):
    arr.sort()
    max_diff = arr[-1][0] - arr[0][0]
    for i in range(len(arr) - 1):
        max_diff = max(max_diff, arr[i + 1][0] - arr[i][1])
    return max_diff
