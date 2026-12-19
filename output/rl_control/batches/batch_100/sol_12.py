def max_difference(pairs):
    """
    Calculate the maximum difference between available pairs in the given tuple list.

    Parameters:
    pairs (list of tuples): A list where each tuple contains two integers.

    Returns:
    int: The maximum difference found between any two pairs.
    """
    max_diff = 0
    for pair in pairs:
        diff = abs(pair[1] - pair[0])
        if diff > max_diff:
            max_diff = diff
    return max_diff

# Check function with provided data points
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
