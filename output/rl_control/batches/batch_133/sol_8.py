import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    :param base_length: The length of the triangular base.
    :param base_width: The width of the triangular base.
    :param height: The height of the prism.
    :return: The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    triangular_area = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = triangular_area * height
    
    return volume

# Test cases to verify the correctness of the function
assert find_Volume(10, 8, 6) == 240
assert find_Volume(3, 2, 2) == 6
assert find_Volume(1, 2, 1) == 1
