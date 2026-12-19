def max_difference(pair_list):
    """
    Find the maximum difference between available pairs in the given tuple list.

    :param pair_list: List of tuples, each containing two integers.
    :return: Maximum difference between any two numbers in the list.
    """
    max_diff = 0
    for pair in pair_list:
        current_diff = abs(pair[0] - pair[1])
        if current_diff > max_diff:
            max_diff = current_diff
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
