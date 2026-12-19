def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area using the formula for the area of a regular tetrahedron
    area = (sqrt(3) * side_length ** 2) / 4
    return area
