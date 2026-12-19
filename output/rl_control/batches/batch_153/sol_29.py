def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0

    # Initialize arrays to store maximum sums of increasing subsequences
    increasing = [arr[i] for i in range(n)]
    # Initialize arrays to store maximum sums of decreasing subsequences
    decreasing = [arr[i] for i in range(n)]

    # Fill increasing arrays
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]

    # Fill decreasing arrays
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]

    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, increasing[i] + decreasing[i] - arr[i])

    return max_sum_bitonic

# Check function with provided data points
def check_solution():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All tests passed!")

check_solution()
