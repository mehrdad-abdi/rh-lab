def max_difference(pair_list):
    # Calculate the difference between the first and second elements of each pair
    differences = [abs(pair[1] - pair[0]) for pair in pair_list]
    # Return the maximum difference found
    return max(differences)

# Check function with provided data points
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
