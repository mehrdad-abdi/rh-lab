def max_sum(arr):
    """
    Finds the maximum sum of a bitonic subsequence in an array.
    
    Parameters:
    arr (list): The input array of integers.
    
    Returns:
    int: The maximum sum of a bitonic subsequence.
    """
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    
    for i in range(n):
        dp_up[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and dp_up[i] < dp_up[j] + arr[i]:
                dp_up[i] = dp_up[j] + arr[i]
    
    for i in range(n - 1, -1, -1):
        dp_down[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dp_down[i] < dp_down[j] + arr[i]:
                dp_down[i] = dp_down[j] + arr[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum

# Check function to verify the correctness of the solution
def check():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
    print("All tests passed!")

check()
