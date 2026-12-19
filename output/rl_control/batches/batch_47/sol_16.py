def max_sum(arr):
    n = len(arr)
    up = [1] * n
    down = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and up[i] <= up[j]:
                up[i] = up[j] + 1
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and down[i] <= down[j]:
                down[i] = down[j] + 1
    return max(sum(up[i] + down[i] - 1 for i in range(n)))

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
