def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0
    
    # Calculate the sum of the original array
    total_sum = sum(arr)
    
    # Iterate through the repeated array
    for i in range(n):
        # Update the current sum by adding the total sum of the array
        current_sum = (current_sum + total_sum) % total_sum
        
        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)
    
    return max_sum

# Check function to verify the correctness of the solution
def check_function():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All test cases passed!")

check_function()
