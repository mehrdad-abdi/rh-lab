def is_octagonal(n):
    # Calculate the octagonal number using the formula
    o = n * (3 * n - 2) // 2
    # Check if the calculated number is equal to n
    return o == n
