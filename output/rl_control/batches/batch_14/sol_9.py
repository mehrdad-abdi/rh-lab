def max_difference(tuple_list):
    # Sort the list based on the second element of each tuple
    sorted_list = sorted(tuple_list, key=lambda x: x[1])
    # Initialize the maximum difference to 0
    max_diff = 0
    # Iterate through the sorted list
    for i in range(len(sorted_list) - 1):
        # Calculate the difference between consecutive tuples
        diff = sorted_list[i + 1][1] - sorted_list[i][0]
        # Update the maximum difference if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    # Return the maximum difference
    return max_diff
