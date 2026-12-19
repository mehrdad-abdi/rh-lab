def difference(n):
    # Sum of cubes of first n natural numbers
    sum_cubes = (n * (n + 1) // 2) ** 2
    # Sum of first n natural numbers
    sum_natural = n * (n + 1) // 2
    # Difference between the two sums
    return sum_cubes - sum_natural
