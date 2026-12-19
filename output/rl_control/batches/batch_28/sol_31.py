def next_Perfect_Square(n):
    # Calculate the square root of n
    root = n ** 0.5
    # Round up the root to the nearest integer
    next_root = int(root) + 1
    # Return the next perfect square
    return next_root ** 2
