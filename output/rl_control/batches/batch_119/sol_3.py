def find_Volume(length, width, height):
    """
    Calculate the volume of a triangular prism.

    :param length: length of the base of the triangular prism
    :param width: width of the base of the triangular prism
    :param height: height of the triangular prism
    :return: volume of the triangular prism
    """
    base_area = 0.5 * length * width
    volume = base_area * height
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
