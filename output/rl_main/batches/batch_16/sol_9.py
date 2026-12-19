def max_sum(arr):
    n = len(arr)
    # Initialize the dp arrays for increasing and decreasing subsequences
    inc = [1] * n
    dec = [1] * n
    max_sum = 0

    # Compute the increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                inc[i] = max(inc[i], inc[j] + 1)

    # Compute the decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                dec[i] = max(dec[i], dec[j] + 1)

    # Compute the maximum sum of a bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, inc[i] + dec[i] - 1)

    return max_sum
