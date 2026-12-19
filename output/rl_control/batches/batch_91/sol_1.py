def max_difference(pairs):
    # Initialize the maximum difference with the difference of the first two pairs
    max_diff = abs(pairs[1][0] - pairs[1][1])
    
    # Iterate through the pairs starting from the second one
    for i in range(1, len(pairs)):
        # Calculate the difference between the current pair and the previous one
        current_diff = abs(pairs[i][0] - pairs[i][1])
        # Update the maximum difference if the current difference is greater
        if current_diff > max_diff:
            max_diff = current_diff
    
    return max_diff
