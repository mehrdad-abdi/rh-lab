def find_Volume(base, height, length):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    base (float): The length of the base of the triangular prism.
    height (float): The height of the triangular base of the prism.
    length (float): The length of the prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base * height
    volume = area_of_triangle * length
    return volume

# Check function with provided data points
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
