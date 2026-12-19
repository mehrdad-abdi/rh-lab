import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.

    Parameters:
    side_length (float): The length of each edge of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # The area of a regular tetrahedron can be calculated using the formula:
    # A = (sqrt(2) * s^2) / 4
    area = (math.sqrt(2) * side_length ** 2) / 4
    return area
