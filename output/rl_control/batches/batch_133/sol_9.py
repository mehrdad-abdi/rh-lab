def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base_length (float): The length of the base of the triangular prism.
    base_width (float): The width of the base of the triangular prism.
    height (float): The height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    base_area = 0.5 * base_length * base_width
    volume = base_area * height
    return volume
