def find_Volume(base_length, base_width, height):
    """
    Calculates the volume of a triangular prism.

    Parameters:
    base_length (float): The length of the base of the triangular prism.
    base_width (float): The width of the base of the triangular prism.
    height (float): The height of the triangular prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    area_base = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = area_base * height
    
    return volume
