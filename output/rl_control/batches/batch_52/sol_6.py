def max_difference(tuple_list):
    # Calculate the difference for each pair and find the maximum
    max_diff = max(b - a for a, b in tuple_list)
    return max_diff
