def max_sub_array_sum_repeated(arr, k, n):
    # Calculate the length of the original array
    n_original = len(arr)
    
    # Calculate the length of the repeated array
    n_total = n_original * k
    
    # Initialize variables to keep track of the maximum sum found
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through each element of the repeated array
    for i in range(n_total):
        # Add the current element to the current sum
        current_sum += arr[i % n_original]
        
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
        
        # If the current sum becomes negative, reset it to zero
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function to verify the correctness of the solution
def check_function():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All tests passed!")

# Run the check function
check_function()
