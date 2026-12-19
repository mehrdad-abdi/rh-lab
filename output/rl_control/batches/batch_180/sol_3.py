def is_octagonal(n):
    # Formula for the nth octagonal number
    return 3 * n * n - 2 * n

# Test cases
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
