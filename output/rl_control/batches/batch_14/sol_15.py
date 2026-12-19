def max_difference(tuple_list):
    """
    Calculate the maximum difference between available pairs in a tuple list.

    Parameters:
    tuple_list (list of tuples): A list of tuples where each tuple contains two integers.

    Returns:
    int: The maximum difference between any two integers in the list.
    """
    # Find the maximum and minimum values in the list
    max_val = max(tuple_list, key=lambda x: x[0])[0]
    min_val = min(tuple_list, key=lambda x: x[1])[1]
    
    # Calculate the maximum difference
    max_diff = max_val - min_val
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
