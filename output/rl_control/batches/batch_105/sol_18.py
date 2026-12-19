def find_Volume(base_length, height, prism_length):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base_length (float): The length of the base of the triangular prism.
    height (float): The height of the triangular prism.
    prism_length (float): The length of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = (base_length * height) / 2
    
    # Calculate the volume of the prism
    volume = base_area * prism_length
    
    return volume

# Check function with provided data points
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
