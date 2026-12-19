import math

def is_octagonal(n):
    # The formula to find the nth octagonal number is n * (3n - 2)
    # We need to check if n satisfies this formula
    for i in range(1, n + 1):
        if i * (3 * i - 2) == n:
            return True
    return False
