def max_difference(pairs):
    # Calculate the difference for each pair and store in a new list
    differences = [b - a for a, b in pairs]
    # Find and return the maximum difference
    return max(differences)
