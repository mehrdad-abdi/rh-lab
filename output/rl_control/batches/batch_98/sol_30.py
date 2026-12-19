import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle face
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area
