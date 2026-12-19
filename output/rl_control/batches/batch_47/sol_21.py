def max_sum(arr):
    if not arr:
        return 0
    
    # Initialize the array to store the maximum sum at each index
    max_sum = [arr[0]] * len(arr)
    
    # Find the maximum sum increasing subsequence ending at each index
    for i in range(1, len(arr)):
        for j in range(i):
            if arr[i] > arr[j] and max_sum[i] < max_sum[j] + arr[i]:
                max_sum[i] = max_sum[j] + arr[i]
    
    # Find the maximum sum decreasing subsequence starting at each index
    for i in range(len(arr) - 2, -1, -1):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j] and max_sum[i] < max_sum[j] + arr[i]:
                max_sum[i] = max_sum[j] + arr[i]
    
    # The maximum sum of a bitonic subsequence is the maximum value in max_sum
    return max(max_sum)
