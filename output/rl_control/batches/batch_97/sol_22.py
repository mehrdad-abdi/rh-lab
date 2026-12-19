def max_sum(arr):
    if not arr:
        return 0
    
    n = len(arr)
    inc = [arr[i] for i in range(n)]
    dec = [arr[i] for i in range(n)]
    
    # Calculate the maximum sum for increasing subsequence ending at each index
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and inc[i] < inc[j] + arr[i]:
                inc[i] = inc[j] + arr[i]
    
    # Calculate the maximum sum for decreasing subsequence ending at each index
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dec[i] < dec[j] + arr[i]:
                dec[i] = dec[j] + arr[i]
    
    # The maximum sum bitonic subsequence will be the maximum value in the merged array
    merged = [max(inc[i], dec[i]) for i in range(n)]
    return max(merged)

# Check function to verify the correctness of the solution
def check_solution():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All test cases passed!")

check_solution()
