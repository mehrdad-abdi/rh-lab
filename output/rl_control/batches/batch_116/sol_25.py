def max_difference(pairs_list):
    """
    Find the maximum difference between available pairs in the given tuple list.

    Args:
    pairs_list (list of tuples): A list of tuples, where each tuple contains two elements.

    Returns:
    int: The maximum difference between any two elements from the pairs.
    """
    max_diff = 0
    for pair in pairs_list:
        diff = abs(pair[0] - pair[1])
        if diff > max_diff:
            max_diff = diff
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
