def is_octagonal(n):
    # The formula to calculate the nth octagonal number is: 3n^2 - 2n
    return 3 * n * n - 2 * n

# Test cases
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
