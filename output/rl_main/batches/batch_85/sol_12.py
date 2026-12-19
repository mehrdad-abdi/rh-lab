from itertools import cycle

def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    for _ in range(k):
        current_sum = 0
        for num in cycle(arr):
            current_sum += num
            max_sum = max(max_sum, current_sum)
    return max_sum
