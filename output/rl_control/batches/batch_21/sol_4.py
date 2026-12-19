def max_difference(arr):
    # Sort the list of tuples based on the first element of each tuple
    sorted_arr = sorted(arr, key=lambda x: x[0])
    max_diff = 0
    # Iterate through the sorted list to find the maximum difference
    for i in range(1, len(sorted_arr)):
        # Calculate the difference between consecutive elements
        diff = sorted_arr[i][0] - sorted_arr[i-1][0]
        # Update max_diff if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    return max_diff
