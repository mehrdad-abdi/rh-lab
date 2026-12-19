def is_octagonal(n):
    # Calculate the potential octagonal number using the formula
    potential_number = 3 * n * n - 2 * n
    # Check if the potential number is a perfect square
    import math
    sqrt_potential = math.isqrt(potential_number)
    if sqrt_potential * sqrt_potential == potential_number:
        return True
    else:
        return False
