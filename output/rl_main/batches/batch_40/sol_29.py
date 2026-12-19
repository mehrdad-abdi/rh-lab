def max_difference(pair_list):
    if not pair_list:
        return 0  # Return 0 if the list is empty

    max_diff = 0  # Initialize max difference to 0

    for pair in pair_list:
        current_diff = pair[1] - pair[0]  # Calculate the difference of each pair
        if current_diff > max_diff:  # Update max_diff if current difference is greater
            max_diff = current_diff

    return max_diff  # Return the maximum difference found
