import math

def find_Volume(base_length, base_width, height):
    """
    Calculates the volume of a triangular prism.

    Args:
    base_length (float): Length of the base of the triangular prism.
    base_width (float): Width of the base of the triangular prism.
    height (float): Height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    area_of_base = 0.5 * base_length * base_width
    volume = area_of_base * height
    return volume

# Test cases to verify the correctness of the function
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
