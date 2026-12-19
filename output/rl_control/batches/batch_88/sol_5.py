def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is given by the formula:
    O_n = 3n^2 - 2n
    """
    return 3 * n**2 - 2 * n

# Test cases
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
