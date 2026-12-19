def max_difference(pair_list):
    # Initialize the maximum difference to a small number
    max_diff = float('-inf')
    # Initialize the current difference for the pair with the smallest first element
    current_diff = float('-inf')
    
    # Iterate through each pair in the list
    for first, second in pair_list:
        # Update the current difference if it's larger than the current one
        current_diff = max(current_diff, second - first)
        # Update the maximum difference if the current difference is larger
        max_diff = max(max_diff, current_diff)
    
    return max_diff
