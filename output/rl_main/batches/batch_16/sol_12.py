def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    # Initialize the first and last bitonic subsequence arrays
    inc = [1] * n
    dec = [1] * n
    max_sum = 0
    # Compute the first bitonic subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and inc[i] <= inc[j]:
                inc[i] = inc[j] + 1
    # Compute the last bitonic subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dec[i] <= dec[j]:
                dec[i] = dec[j] + 1
    # Find the maximum sum of a bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, inc[i] + dec[i] - 1)
    return max_sum
