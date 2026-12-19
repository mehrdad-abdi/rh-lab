def max_sub_array_sum_repeated(arr, n, k):
    # Concatenate the given array k times
    repeated_arr = arr * k
    
    # Initialize variables to keep track of the current sum and the maximum sum found
    current_sum = 0
    max_sum = float('-inf')
    
    # Iterate through the concatenated array to find the maximum subarray sum
    for num in repeated_arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

# Check function to verify the correctness of the solution
def check():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All tests passed!")

# Run the check function
check()
