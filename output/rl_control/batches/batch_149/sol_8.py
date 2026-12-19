def max_sub_array_sum_repeated(arr, k, times):
    total_sum = 0
    max_sum = float('-inf')
    current_sum = 0
    
    for num in arr * times:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function with provided data points
def check_solution():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All tests passed!")

check_solution()
