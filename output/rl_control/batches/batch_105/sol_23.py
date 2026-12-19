def find_Volume(length, width, height):
    """
    Calculate the volume of a triangular prism.

    :param length: Length of the base of the triangle.
    :param width: Width of the base of the triangle.
    :param height: Height of the prism.
    :return: Volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = (length * width) / 2
    
    # Calculate the volume of the prism
    volume = base_area * height
    
    return volume

# Check function with provided data points
assert find_Volume(10, 8, 6) == 240
assert find_Volume(3, 2, 2) == 6
assert find_Volume(1, 2, 1) == 1
