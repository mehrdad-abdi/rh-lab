def max_sub_array_sum_repeated(arr, k, rep):
    max_sum = float('-inf')
    current_sum = 0
    
    for _ in range(rep):
        for num in arr:
            current_sum += num
            max_sum = max(max_sum, current_sum)
        
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function to verify the correctness of the solution
def check_function():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All test cases passed!")

check_function()
