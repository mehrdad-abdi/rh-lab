def max_difference(pairs):
    # Extract the second element of each pair and sort them in descending order
    second_elements = sorted([pair[1] for pair in pairs], reverse=True)
    # Find the maximum difference between consecutive elements in the sorted list
    max_diff = second_elements[1] - second_elements[0]
    return max_diff
