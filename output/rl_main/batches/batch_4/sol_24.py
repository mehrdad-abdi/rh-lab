def max_difference(pairs):
    # Sort the list of pairs based on the first element of each pair
    pairs.sort()
    # Initialize the maximum difference to zero
    max_diff = 0
    # Iterate through the sorted list of pairs
    for i in range(1, len(pairs)):
        # Calculate the difference between the current pair and the previous pair
        current_diff = pairs[i][0] - pairs[i-1][0]
        # Update the maximum difference if the current difference is greater
        max_diff = max(max_diff, current_diff)
    # Return the maximum difference
    return max_diff
