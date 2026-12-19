def max_difference(pairs):
    # Calculate the difference between each pair and find the maximum
    differences = [b - a for a, b in pairs]
    return max(differences)
