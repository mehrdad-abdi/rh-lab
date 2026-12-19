def find_Volume(base_length, base_width, height):
    """
    Calculates the volume of a triangular prism.

    Parameters:
    - base_length: Length of the base of the triangular prism.
    - base_width: Width of the base of the triangular prism.
    - height: Height of the triangular prism.

    Returns:
    - The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = (base_length * base_width) / 2
    # Calculate the volume of the prism
    volume = base_area * height
    return volume
