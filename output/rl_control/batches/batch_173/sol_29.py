def max_difference(pairs_list):
    if not pairs_list:
        return 0  # Return 0 if the list is empty

    max_diff = float('-inf')  # Initialize max_diff to negative infinity
    for pair in pairs_list:
        # Calculate the absolute difference between each pair
        diff = abs(pair[0] - pair[1])
        if diff > max_diff:
            max_diff = diff  # Update max_diff if the current difference is greater

    return max_diff
