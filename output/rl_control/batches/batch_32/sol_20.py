def max_difference(lst):
    # Sort the list of pairs by the second element in each pair
    lst.sort(key=lambda x: x[1])
    # Initialize the maximum difference as negative infinity
    max_diff = float('-inf')
    # Iterate through the sorted list, starting from the second pair
    for i in range(1, len(lst)):
        # Calculate the difference between the current pair and the previous one
        diff = lst[i][0] - lst[i-1][0]
        # Update the maximum difference if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    # Return the maximum difference found
    return max_diff
