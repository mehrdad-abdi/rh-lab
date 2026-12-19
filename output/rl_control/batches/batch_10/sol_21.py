def is_octagonal(n):
    # The formula for the nth octagonal number is: 3n^2 - 2n
    return (3 * n**2 - 2 * n) % 8 == 0
