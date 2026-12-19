import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Args:
    base_length (float): Length of the base of the triangle.
    base_width (float): Width of the base of the triangle.
    height (float): Height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    base_area = 0.5 * base_length * base_width
    volume = base_area * height
    return volume

# Check function with provided data points
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
