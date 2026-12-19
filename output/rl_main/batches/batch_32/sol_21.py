def max_difference(arr):
    max_diff = 0
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            diff = arr[j][0] - arr[i][0]
            if diff > max_diff:
                max_diff = diff
    return max_diff
