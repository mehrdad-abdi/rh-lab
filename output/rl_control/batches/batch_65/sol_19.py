def is_octagonal(n):
    # The formula to calculate the nth octagonal number is given by:
    # octagonal_number = 3n^2 - 2n
    # We use integer division to ensure we get the exact nth number without the remainder.
    return 3 * n**2 - 2 * n
