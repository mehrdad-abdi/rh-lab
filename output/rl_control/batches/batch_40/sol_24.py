def max_difference(lst):
    lst.sort(key=lambda x: x[1])  # Sort the list based on the second element of each tuple
    max_diff = 0  # Initialize the maximum difference to 0
    for i in range(len(lst) - 1):
        diff = lst[i + 1][1] - lst[i][0]  # Calculate the difference between current and next pair
        if diff > max_diff:
            max_diff = diff  # Update the maximum difference if current difference is greater
    return max_diff
