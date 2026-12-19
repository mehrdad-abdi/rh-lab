import math

def find_Volume(base_length, base_width, height):
    """
    Calculates the volume of a triangular prism.
    
    Parameters:
    base_length (float): The length of the base of the triangular prism.
    base_width (float): The width of the base of the triangular prism.
    height (float): The height of the prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the base triangle
    base_area = (base_length * base_width) / 2
    # Calculate the volume of the prism
    volume = base_area * height
    return volume

# Test cases to verify the correctness of the function
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
