import math

def find_Volume(base, height, prism_height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base (float): The base area of the triangular prism.
    height (float): The height of the triangular base.
    prism_height (float): The height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    return (1/2) * base * height * prism_height

# Check function with provided data points
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
