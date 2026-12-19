from typing import List

def max_sub_array_sum_repeated(nums: List[int], repeat_count: int, times: int) -> int:
    # Concatenate the array k times
    modified_array = nums * times
    
    # Initialize variables to keep track of the maximum sum found
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through each element in the modified array
    for num in modified_array:
        # Update the current sum by adding the current number
        current_sum += num
        
        # If the current sum is greater than the maximum sum, update the maximum sum
        if current_sum > max_sum:
            max_sum = current_sum
        
        # If the current sum becomes negative, reset it to 0
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function to verify the correctness of the solution
def check():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All tests passed!")

check()
