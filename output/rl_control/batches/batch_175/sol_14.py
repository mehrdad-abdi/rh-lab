import math

def find_Volume(base_length, height, length):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    - base_length: Length of the base of the triangle.
    - height: Height of the triangle.
    - length: Length of the prism.

    Returns:
    - Volume of the triangular prism.
    """
    # Calculate the area of the base triangle
    base_area = (base_length * height) / 2
    # Calculate the volume of the prism
    volume = base_area * length
    return volume

# Check function with provided data points
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
