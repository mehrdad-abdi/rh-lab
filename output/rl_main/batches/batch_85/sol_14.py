def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = max_ending_here = 0
    for i in range(n * k):
        max_ending_here += arr[i % n]
        if max_so_far < max_ending_here:
            max_so_far = max_ending_here
        if max_ending_here < 0:
            max_ending_here = 0
    return max_so_far
