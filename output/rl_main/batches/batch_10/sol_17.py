import math

def is_octagonal(n):
    # The formula for the nth octagonal number is 3n^2 - 2n
    # Solving for n: 3n^2 - 2n - n = 0 => 3n^2 - 3n = 0 => n(3n - 3) = 0
    # So, n = 0 or n = 1 (but n=0 is not a valid octagonal number, as there is no zeroth octagonal number)
    n = (2 + math.sqrt(1 + 12 * n)) / 6
    return n.is_integer() and n > 0  # Check if n is a positive integer
