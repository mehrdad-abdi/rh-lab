def next_Perfect_Square(n):
    # Calculate the square root of n
    root = int(n**0.5)
    # Square the root to get the next perfect square
    return (root + 1)**2
