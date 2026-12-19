import math

def area_tetrahedron(side):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    side (float): The length of one side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle face
    face_area = (math.sqrt(3) / 4) * (side ** 2)
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area
