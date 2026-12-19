import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.
    
    Args:
    side_length (float): The length of one side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one of the four triangular faces
    area_of_face = math.sqrt(3) * (side_length ** 2) / 4
    # Calculate the total area of the tetrahedron
    total_area = 4 * area_of_face
    return total_area
