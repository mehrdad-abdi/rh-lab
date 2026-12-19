def find_Volume(base, height, depth):
    """
    Calculates the volume of a triangular prism.
    
    Args:
    base (float): The length of the base of the triangular prism.
    height (float): The height of the triangular prism.
    depth (float): The depth of the triangular prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base * height
    volume = area_of_triangle * depth
    return volume
