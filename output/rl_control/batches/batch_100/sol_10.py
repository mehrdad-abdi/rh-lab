def max_difference(pairs):
    # Calculate the maximum difference for each pair
    differences = [abs(x[0] - x[1]) for x in pairs]
    # Return the maximum difference found
    return max(differences)

# Test cases to verify the correctness of the function
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
