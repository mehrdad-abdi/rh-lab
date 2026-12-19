def is_octagonal(n):
    # Formula to calculate the nth octagonal number
    return n * (3 * n - 2)

# Test cases
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
