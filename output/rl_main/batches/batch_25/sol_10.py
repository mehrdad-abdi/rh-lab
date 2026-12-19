import math

def is_octagonal(n):
    # Octagonal number formula: n * (3n - 2)
    # Check if n is a perfect square
    sqrt_n = math.sqrt(n)
    if sqrt_n.is_integer():
        # Calculate the possible n value
        n_value = (sqrt_n + 1) // 3
        # Check if n_value * (3n_value - 2) equals n
        return n_value * (3 * n_value - 2) == n
    return False
