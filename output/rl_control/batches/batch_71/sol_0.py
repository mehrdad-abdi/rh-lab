def max_difference(tuple_list):
    # Initialize the minimum value with the first element of the first tuple
    min_val = tuple_list[0][0]
    # Initialize the maximum difference to a very small number
    max_diff = float('-inf')
    
    # Iterate through each tuple in the list
    for a, b in tuple_list:
        # Update the minimum value to the smallest of the current minimum and the first element of the tuple
        min_val = min(min_val, a)
        # Update the maximum difference to the maximum of the current maximum difference and the difference between the second element and the minimum value
        max_diff = max(max_diff, b - min_val)
    
    # Return the maximum difference found
    return max_diff
