def next_Perfect_Square(n):
    """Return the next perfect square greater than n."""
    root = int(n ** 0.5)
    if root ** 2 == n:
        return (root + 1) ** 2
    else:
        return root ** 2 + 2 * root + 1

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
