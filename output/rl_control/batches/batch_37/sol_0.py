def is_octagonal(n):
    if n < 1:
        return False
    # Calculate the nth octagonal number using the formula
    octagonal_number = 3 * n * n - 2 * n
    return octagonal_number
