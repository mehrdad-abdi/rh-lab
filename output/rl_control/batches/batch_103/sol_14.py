def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0
    for i in range(n * k):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum

# Check function to verify the correctness of the solution
def check_function():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All tests passed!")

check_function()
