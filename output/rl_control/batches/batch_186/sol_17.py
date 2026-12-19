import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base_length (float): Length of the base of the triangular prism.
    base_width (float): Width of the base of the triangular prism.
    height (float): Height of the triangular prism.

    Returns:
    float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base_length * base_width
    volume = area_of_triangle * height
    return volume
