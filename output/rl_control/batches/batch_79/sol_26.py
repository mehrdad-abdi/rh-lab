def find_Volume(base_length, height, prism_height):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    - base_length: Length of the base of the triangular prism.
    - height: Height of the triangular base.
    - prism_height: Height of the prism.
    
    Returns:
    - The volume of the triangular prism.
    """
    base_area = 0.5 * base_length * height
    total_volume = base_area * prism_height
    return total_volume

# Test cases
assert find_Volume(10, 8, 6) == 240
assert find_Volume(3, 2, 2) == 6
assert find_Volume(1, 2, 1) == 1
