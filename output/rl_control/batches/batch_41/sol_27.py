import math

def area_tetrahedron(side):
    """
    Calculate the area of a tetrahedron given its side length.
    
    Args:
    side (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one face of the tetrahedron
    face_area = (math.sqrt(3) / 4) * (side ** 2)
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area
