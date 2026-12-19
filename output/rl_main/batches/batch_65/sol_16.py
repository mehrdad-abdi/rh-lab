import math

def is_octagonal(n):
    # Calculate the potential octagonal number
    potential_number = (8 * n * n - 3) / 2
    
    # Check if the potential number is an integer
    return math.isclose(potential_number, round(potential_number))
