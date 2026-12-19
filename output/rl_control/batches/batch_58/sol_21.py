def find_Volume(a, b, c):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    a (float): The length of the base of the triangle.
    b (float): The height of the triangle.
    c (float): The length of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the base triangle
    base_area = 0.5 * a * b
    # Calculate the volume of the prism
    volume = base_area * c
    return volume
