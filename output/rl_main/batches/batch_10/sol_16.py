import math

def is_octagonal(n):
    # Calculate the potential octagonal number
    potential = (8 * n**2 - 7) / 3
    # Check if the potential is an integer and within the expected range
    return int(potential) == potential and 1 <= potential <= 45000
