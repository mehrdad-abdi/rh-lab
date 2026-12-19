import numpy as np

def max_sub_array_sum_repeated(arr, k, n):
    def max_sum_subarray(arr):
        n = len(arr)
        dp = [0] * n
        dp[0] = arr[0]
        max_sum = arr[0]
        for i in range(1, n):
            dp[i] = max(arr[i], dp[i-1] + arr[i])
            max_sum = max(max_sum, dp[i])
        return max_sum

    # Create the modified array by repeating arr k times
    modified_array = np.tile(arr, k)
    
    # Find the maximum sum of a contiguous subarray in the modified array
    return max_sum_subarray(modified_array)
