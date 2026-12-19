def max_difference(pairs):
    # Sort the pairs based on the second element of each pair
    sorted_pairs = sorted(pairs, key=lambda x: x[1])
    # Initialize the maximum difference to a very small number
    max_diff = float('-inf')
    # Iterate through the sorted pairs starting from the second pair
    for i in range(1, len(sorted_pairs)):
        # Calculate the difference between the current pair and the previous pair
        current_diff = sorted_pairs[i][1] - sorted_pairs[i-1][1]
        # Update the maximum difference if the current difference is greater
        max_diff = max(max_diff, current_diff)
    # Return the maximum difference found
    return max_diff
