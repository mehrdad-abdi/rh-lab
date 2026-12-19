def max_sub_array_sum_repeated(arr, k, repeat):
    # Calculate the sum of the original array
    original_sum = sum(arr)
    # If the sum is negative, no subarray can have a sum greater than the original sum
    if original_sum < 0:
        return original_sum
    # Initialize variables to store the maximum sum found and the current sum
    max_sum = original_sum
    current_sum = original_sum
    # Iterate through the modified array, repeating it k times
    for i in range(repeat):
        for j in range(len(arr)):
            current_sum += arr[j]
            if current_sum > max_sum:
                max_sum = current_sum
            # Reset the current sum if it becomes negative
            if current_sum < 0:
                current_sum = 0
    return max_sum
