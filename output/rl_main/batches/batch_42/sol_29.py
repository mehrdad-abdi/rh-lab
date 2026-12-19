def is_octagonal(n):
    # Formula to calculate the nth octagonal number
    octagonal_number = 4 * n * n - 3
    # Check if the calculated number is equal to n
    return octagonal_number == n
