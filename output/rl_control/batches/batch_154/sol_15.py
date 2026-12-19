import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    - base_length (float): The length of the base of the triangular prism.
    - base_width (float): The width of the base of the triangular prism.
    - height (float): The height of the triangular prism.

    Returns:
    - float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base_length * base_width
    volume = area_of_triangle * height
    return volume

# Check function with provided data points
def check_solution():
    assert find_Volume(10, 8, 6) == 240
    assert find_Volume(3, 2, 2) == 6
    assert find_Volume(1, 2, 1) == 1
    print("All test cases passed.")

check_solution()
