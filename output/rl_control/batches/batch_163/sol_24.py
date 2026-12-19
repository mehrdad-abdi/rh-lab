def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.
    
    :param base_length: Length of the base of the triangular prism.
    :param base_width: Width of the base of the triangular prism.
    :param height: Height of the prism.
    :return: Volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = base_area * height
    
    return volume
