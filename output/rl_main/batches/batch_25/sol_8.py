def is_octagonal(n):
    # Calculate the potential octagonal number
    potential_octagonal = n * (3 * n - 1) // 2
    # Check if the potential is a perfect square
    if round(potential_octagonal**0.5)**2 == potential_octagonal:
        return True
    return False
