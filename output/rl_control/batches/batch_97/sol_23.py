def max_sum(arr):
    n = len(arr)
    max_sum_subseq = [[0] * n for _ in range(n)]
    max_sum_bitonic = [[0] * n for _ in range(n)]
    
    for i in range(n):
        max_sum_subseq[i][i] = arr[i]
    
    for length in range(2, n + 1):
        for start in range(n - length + 1):
            end = start + length - 1
            for mid in range(start, end):
                subseq_sum = max_sum_subseq[start][mid] + max_sum_subseq[mid + 1][end] + arr[start] + arr[end]
                max_sum_subseq[start][end] = max(max_sum_subseq[start][end], subseq_sum)
            
            for mid in range(start, end):
                bitonic_sum = max_sum_subseq[start][mid] + max_sum_subseq[mid + 1][end] + arr[start] + arr[end]
                max_sum_bitonic[start][end] = max(max_sum_bitonic[start][end], bitonic_sum)
    
    max_sum_result = max(max_sum_subseq[i][j] for i in range(n) for j in range(n))
    max_sum_bitonic_result = max(max_sum_bitonic[i][j] for i in range(n) for j in range(n))
    
    return max(max_sum_result, max_sum_bitonic_result)

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
