def find_Volume(base, height, depth):
    """
    Calculate the volume of a triangular prism.

    Args:
    base (float): The base length of the triangular prism.
    height (float): The height of the triangular prism.
    depth (float): The depth of the triangular prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    triangular_base_area = 0.5 * base * height
    # Calculate the volume of the prism
    volume = triangular_base_area * depth
    return volume
