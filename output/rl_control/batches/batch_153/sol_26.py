def max_sum(nums):
    n = len(nums)
    if n == 0:
        return 0
    
    inc = [nums[i] for i in range(n)]
    dec = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i] and inc[i] < inc[j] + nums[i]:
                inc[i] = inc[j] + nums[i]
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if nums[j] < nums[i] and dec[i] < dec[j] + nums[i]:
                dec[i] = dec[j] + nums[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, inc[i] + dec[i] - nums[i])
    
    return max_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All tests passed!")

check_solution()
