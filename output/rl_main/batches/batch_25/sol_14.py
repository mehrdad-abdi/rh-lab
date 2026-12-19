def is_octagonal(n):
    # Calculate the nth octagonal number using the formula
    octagonal_num = 3 * n * (n - 1)
    # Check if the calculated number is equal to the input n
    return octagonal_num == n
