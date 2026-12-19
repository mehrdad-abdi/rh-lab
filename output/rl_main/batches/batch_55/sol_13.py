import math

def is_octagonal(n):
    # Calculate the potential octagonal number
    potential_octagonal = (3 * n**2 - 1) / 2
    # Check if the potential number is an integer
    return potential_octagonal.is_integer()
