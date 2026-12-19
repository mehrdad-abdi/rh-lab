import math

def area_tetrahedron(side):
    """
    Calculate the area of a tetrahedron given its side length.
    
    The formula used is:
    Area = sqrt(3) / 4 * side^2
    
    Args:
    side (float): The length of the side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    return math.sqrt(3) / 4 * side ** 2
