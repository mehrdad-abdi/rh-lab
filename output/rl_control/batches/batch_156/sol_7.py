def max_difference(pairs):
    # Initialize the maximum difference to negative infinity
    max_diff = float('-inf')
    
    # Iterate through each pair in the list
    for pair in pairs:
        # Calculate the difference between the two elements in the pair
        diff = abs(pair[0] - pair[1])
        # Update the maximum difference if the current difference is greater
        if diff > max_diff:
            max_diff = diff
    
    # Return the maximum difference found
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
