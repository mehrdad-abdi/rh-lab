def max_difference(pairs):
    # Calculate the difference for each pair
    differences = [abs(pair[0] - pair[1]) for pair in pairs]
    # Return the maximum difference found
    return max(differences)
