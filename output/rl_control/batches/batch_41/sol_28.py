import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.

    Parameters:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one of the four triangular faces
    face_area = math.sqrt(3) / 4 * (side_length ** 2)
    # Calculate the total area of the tetrahedron (4 faces)
    total_area = 4 * face_area
    return total_area
