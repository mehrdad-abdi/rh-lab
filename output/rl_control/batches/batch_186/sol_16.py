def find_Volume(base, height, depth):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    base (float): The base length of the triangular prism.
    height (float): The height of the triangular base.
    depth (float): The depth of the prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    area_of_base = (base * height) / 2
    volume = area_of_base * depth
    return volume
