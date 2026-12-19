def max_difference(arr):
    # Sort the array based on the second element of each tuple
    sorted_arr = sorted(arr, key=lambda x: x[1])
    # Initialize the maximum difference to 0
    max_diff = 0
    # Iterate through the sorted array starting from the second tuple
    for i in range(1, len(sorted_arr)):
        # Update the maximum difference if the difference between the current and previous tuple is greater
        max_diff = max(max_diff, sorted_arr[i][0] - sorted_arr[i - 1][0])
    # Return the maximum difference
    return max_diff
