def max_sum(arr):
    def bitonic_subsequence(arr, left, right):
        if left == right:
            return arr[left]
        mid = (left + right) // 2
        left_subseq = bitonic_subsequence(arr, left, mid)
        right_subseq = bitonic_subsequence(arr, mid + 1, right)
        max_left = arr[mid]
        max_right = arr[mid]
        for i in range(mid - 1, left - 1, -1):
            if arr[i] > max_left:
                max_left = arr[i]
        for i in range(mid + 1, right + 1):
            if arr[i] > max_right:
                max_right = arr[i]
        return max(max_left + max_right + arr[mid], left_subseq, right_subseq)

    n = len(arr)
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, bitonic_subsequence(arr, 0, i) + bitonic_subsequence(arr, i, n - 1))
    return max_sum
