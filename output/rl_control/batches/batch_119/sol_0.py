import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    - base_length: Length of the triangular base.
    - base_width: Width of the triangular base.
    - height: Height of the prism.
    
    Returns:
    - The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = base_area * height
    
    return volume

# Check function with provided data points
assert find_Volume(10, 8, 6) == 240
assert find_Volume(3, 2, 2) == 6
assert find_Volume(1, 2, 1) == 1
