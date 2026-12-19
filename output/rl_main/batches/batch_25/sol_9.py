import math

def is_octagonal(n):
    # Calculate the potential octagonal number using the formula
    potential_number = (3 * n**2 - 1) / 2
    
    # Check if the potential number is an integer
    if math.isclose(potential_number, round(potential_number), rel_tol=1e-9):
        return round(potential_number)
    else:
        return None
