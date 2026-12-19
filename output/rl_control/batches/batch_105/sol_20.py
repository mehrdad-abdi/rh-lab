def find_Volume(length, width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    length (float): The length of the base of the triangle.
    width (float): The width of the base of the triangle.
    height (float): The height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    base_area = 0.5 * length * width
    volume = base_area * height
    return volume

# Test cases
assert find_Volume(10, 8, 6) == 240
assert find_Volume(3, 2, 2) == 6
assert find_Volume(1, 2, 1) == 1
